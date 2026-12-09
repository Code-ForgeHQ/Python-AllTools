"""File integrity and keyed message authentication helpers."""

from __future__ import annotations

import hashlib
import hmac
from pathlib import Path


def sha256_file(path: str | Path, *, chunk_size: int = 1_048_576) -> str:
    """Return a streaming SHA-256 hex digest for a file."""
    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero")
    digest = hashlib.sha256()
    with Path(path).expanduser().open("rb") as stream:
        while chunk := stream.read(chunk_size):
            digest.update(chunk)
    return digest.hexdigest()


def hmac_sha256(message: bytes, secret: bytes) -> str:
    """Create an HMAC-SHA256 hex digest."""
    if not secret:
        raise ValueError("secret must not be empty")
    return hmac.new(secret, message, hashlib.sha256).hexdigest()


def verify_hmac_sha256(message: bytes, secret: bytes, expected: str) -> bool:
    """Verify an HMAC using constant-time digest comparison."""
    if not secret:
        raise ValueError("secret must not be empty")
    actual = hmac.new(secret, message, hashlib.sha256).hexdigest()
    return hmac.compare_digest(actual, expected.lower())
