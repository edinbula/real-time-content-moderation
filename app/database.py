import sqlite3
from datetime import datetime

DB_PATH = "data/moderation.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS moderation_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        content_type TEXT,
        input_text TEXT,
        file_path TEXT,
        label TEXT,
        score REAL,
        reason TEXT,
        created_at TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_log(content_type, input_text, file_path, label, score, reason):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO moderation_logs (
        content_type,
        input_text,
        file_path,
        label,
        score,
        reason,
        created_at
    )
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        content_type,
        input_text,
        file_path,
        label,
        score,
        reason,
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()


def get_logs():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, content_type, label, score, reason, created_at
    FROM moderation_logs
    ORDER BY id DESC
    """)

    rows = cursor.fetchall()
    conn.close()

    return rows