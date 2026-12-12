import sqlite3
from pathlib import Path
from datetime import datetime, timezone
from config import DATABASE_PATH


def _connect():
    path = Path(DATABASE_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(path)


def init_db():
    with _connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                task TEXT NOT NULL,
                final_report TEXT,
                status TEXT NOT NULL,
                review_count INTEGER NOT NULL DEFAULT 0
            )
        """)
        conn.commit()


def save_task(task: str, final_report: str, status: str, review_count: int):
    created_at = datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M")
    with _connect() as conn:
        cursor = conn.execute(
            """INSERT INTO tasks
            (created_at, task, final_report, status, review_count)
            VALUES (?, ?, ?, ?, ?)""",
            (created_at, task, final_report, status, review_count),
        )
        conn.commit()
        return cursor.lastrowid


def list_tasks(limit: int = 20):
    with _connect() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT * FROM tasks ORDER BY id DESC LIMIT ?",
            (limit,),
        ).fetchall()
        return [dict(row) for row in rows]
