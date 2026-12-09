"""SQLite wrapper with parameter-friendly operations and nested transactions."""

from __future__ import annotations

import sqlite3
import threading
from collections.abc import Iterator, Mapping, Sequence
from contextlib import contextmanager
from pathlib import Path
from typing import Any


class SQLiteDatabase:
    """Manage a SQLite connection with row mappings and nested savepoints.

    Always pass SQL parameters separately. Never interpolate untrusted values into query text.
    """

    def __init__(self, path: str | Path = ":memory:", *, timeout: float = 5.0) -> None:
        self.path = str(path)
        self._connection = sqlite3.connect(
            self.path, timeout=timeout, isolation_level=None, check_same_thread=False
        )
        self._connection.row_factory = sqlite3.Row
        self._lock = threading.RLock()
        self._depth = 0
        self._closed = False

    def execute(
        self, sql: str, parameters: Sequence[Any] | Mapping[str, Any] = ()
    ) -> int:
        """Execute one statement and return affected-row count."""
        with self._lock:
            self._ensure_open()
            return self._connection.execute(sql, parameters).rowcount

    def fetch_all(
        self, sql: str, parameters: Sequence[Any] | Mapping[str, Any] = ()
    ) -> list[dict[str, Any]]:
        """Execute a query and return rows as dictionaries."""
        with self._lock:
            self._ensure_open()
            cursor = self._connection.execute(sql, parameters)
            return [dict(row) for row in cursor.fetchall()]

    @contextmanager
    def transaction(self) -> Iterator[SQLiteDatabase]:
        """Start a transaction or nested savepoint and roll back on failure."""
        with self._lock:
            self._ensure_open()
            level = self._depth
            savepoint = f"python_alltools_sp_{level}"
            if level == 0:
                self._connection.execute("BEGIN")
            else:
                self._connection.execute(f"SAVEPOINT {savepoint}")
            self._depth += 1
            try:
                yield self
            except Exception:
                self._depth -= 1
                if level == 0:
                    self._connection.execute("ROLLBACK")
                else:
                    self._connection.execute(f"ROLLBACK TO SAVEPOINT {savepoint}")
                    self._connection.execute(f"RELEASE SAVEPOINT {savepoint}")
                raise
            else:
                self._depth -= 1
                if level == 0:
                    self._connection.execute("COMMIT")
                else:
                    self._connection.execute(f"RELEASE SAVEPOINT {savepoint}")

    def close(self) -> None:
        """Close the SQLite connection once."""
        with self._lock:
            if not self._closed:
                self._connection.close()
                self._closed = True

    def _ensure_open(self) -> None:
        if self._closed:
            raise RuntimeError("Database connection is closed")

    def __enter__(self) -> SQLiteDatabase:
        self._ensure_open()
        return self

    def __exit__(self, exc_type: object, exc: object, traceback: object) -> None:
        self.close()
