import sqlite3
import json
from pathlib import Path

DB_PATH = Path("data/scheduler.db")


def init_db(db_path=DB_PATH):
    db_path = Path(db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(db_path) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS runs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                engine TEXT NOT NULL,
                objective TEXT NOT NULL,
                status TEXT NOT NULL,
                plan_json TEXT NOT NULL,
                kpis_json TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()


def save_run(engine, objective, status, plan, kpis, db_path=DB_PATH):
    init_db(db_path)

    with sqlite3.connect(db_path) as conn:
        cursor = conn.execute("""
            INSERT INTO runs (
                engine, objective, status, plan_json, kpis_json
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            engine,
            objective,
            status,
            json.dumps(plan),
            json.dumps(kpis)
        ))

        return cursor.lastrowid


def get_recent_runs(limit=20, db_path=DB_PATH):
    init_db(db_path)

    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row

        rows = conn.execute("""
            SELECT * FROM runs
            ORDER BY id DESC
            LIMIT ?
        """, (limit,)).fetchall()

    results = []

    for row in rows:
        item = dict(row)
        item["plan"] = json.loads(item.pop("plan_json"))
        item["kpis"] = json.loads(item.pop("kpis_json"))
        results.append(item)

    return results