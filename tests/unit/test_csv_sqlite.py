import pytest

from python_alltools.data_science import profile_csv
from python_alltools.databases import SQLiteDatabase


def test_csv_profile(tmp_path):
    source = tmp_path / "values.csv"
    source.write_text("name,score\nA,10\nB,20\nC,\n", encoding="utf-8")
    profile = profile_csv(source)
    assert profile.row_count == 3
    assert profile.empty_cells == 1
    assert profile.numeric_columns["score"].mean == 15
    assert len(profile.sample) == 3


def test_sqlite_parameterized_query_and_transaction():
    with SQLiteDatabase() as database:
        database.execute("CREATE TABLE items (id INTEGER PRIMARY KEY, name TEXT)")
        with database.transaction():
            database.execute("INSERT INTO items(name) VALUES (?)", ("alpha",))
            with database.transaction():
                database.execute("INSERT INTO items(name) VALUES (?)", ("beta",))
        rows = database.fetch_all("SELECT name FROM items ORDER BY id")
        assert [row["name"] for row in rows] == ["alpha", "beta"]


def test_sqlite_nested_rollback():
    with SQLiteDatabase() as database:
        database.execute("CREATE TABLE numbers (value INTEGER)")
        with database.transaction():
            database.execute("INSERT INTO numbers VALUES (1)")
            with pytest.raises(RuntimeError):
                with database.transaction():
                    database.execute("INSERT INTO numbers VALUES (2)")
                    raise RuntimeError("rollback savepoint")
        assert database.fetch_all("SELECT value FROM numbers") == [{"value": 1}]
