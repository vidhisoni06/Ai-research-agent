import sqlite3
from contextlib import closing
from datetime import datetime

DB_FILE = "research_history.db"


def connect():
    connection = sqlite3.connect(DB_FILE)
    connection.execute("""CREATE TABLE IF NOT EXISTS researches (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        topic TEXT, created_at TEXT, report TEXT)""")
    connection.execute("""CREATE TABLE IF NOT EXISTS sources (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        research_id INTEGER, label TEXT, type TEXT,
        title TEXT, url TEXT, published TEXT)""")
    return connection


def save_research(topic, report, sources):
    # "with connection" saves everything together, or nothing on failure
    with closing(connect()) as connection, connection:
        now = datetime.now().strftime("%Y-%m-%d %H:%M")
        cursor = connection.execute(
            "INSERT INTO researches (topic, created_at, report) VALUES (?, ?, ?)",
            (topic, now, report),
        )
        connection.executemany(
            "INSERT INTO sources (research_id, label, type, title, url, published) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            [(cursor.lastrowid, s["id"], s["type"], s["title"], s["url"],
              s.get("published")) for s in sources],
        )


def get_history(limit=10):
    with closing(connect()) as connection:
        return connection.execute(
            "SELECT id, topic, created_at, report FROM researches "
            "ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()