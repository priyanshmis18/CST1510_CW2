import os
import sqlite3
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "datasets")

USERS_DB = os.path.join(DATA_DIR, "users.db")

DATABASES = {
    "ai_models": {
        "db_path": os.path.join(DATA_DIR, "ai_models.db"),
        "csv_path": os.path.join(DATA_DIR, "ai_models.csv"),
        "table": "ai_models",
        "id_col": "model_id",
    },
    "security_events": {
        "db_path": os.path.join(DATA_DIR, "cyber_incidents.db"),
        "csv_path": os.path.join(DATA_DIR, "security_events.csv"),
        "table": "security_events",
        "id_col": "event_id",
    },
    "support_tickets": {
        "db_path": os.path.join(DATA_DIR, "it_ops.db"),
        "csv_path": os.path.join(DATA_DIR, "support_tickets.csv"),
        "table": "support_tickets",
        "id_col": "ticket_id",
    },
}


def get_connection(db_path: str):
    return sqlite3.connect(db_path, check_same_thread=False)


def get_users_connection():
    return get_connection(USERS_DB)


def get_domain_connection(domain_key: str):
    info = DATABASES[domain_key]
    return get_connection(info["db_path"])


def init_users_db():
    conn = get_users_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password_hash TEXT NOT NULL,
            role TEXT DEFAULT 'user'
        )
        """
    )
    conn.commit()
    conn.close()


def init_domain_db(domain_key: str):
    info = DATABASES[domain_key]
    conn = get_connection(info["db_path"])
    exists = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
        (info["table"],),
    ).fetchone()
    if not exists and os.path.exists(info["csv_path"]):
        df = pd.read_csv(info["csv_path"])
        df.to_sql(info["table"], conn, if_exists="replace", index=False)
    conn.close()


def init_all_dbs():
    init_users_db()
    for key in DATABASES:
        init_domain_db(key)
