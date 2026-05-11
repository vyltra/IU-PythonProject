from database import Database
from sqlalchemy import inspect


def test_database_creates_tables(tmp_path):
    db_path = tmp_path / "test_functions.db"

    database = Database(db_path)
    database.create_tables()

    inspector = inspect(database.engine)
    tables = inspector.get_table_names()

    assert "training_data" in tables
    assert "ideal_functions" in tables
    assert "test_data" in tables
    assert "test_results" in tables
    assert "selected_ideal_functions" in tables