import sqlite3
from pathlib import Path

# Путь к файлу базы: корень проекта -> папка test_data -> файл database.db
DB_PATH = Path(__file__).parent.parent / "test_data" / "my_shared_database.db"


def get_data_from_db(record_id: int = 1):
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT title FROM pr WHERE id = ?", (record_id,))
        row = cursor.fetchone()
    return row[0] if row else None
