import pandas as pd
from backend.connection import DATABASES, get_domain_connection


def load_table(domain_key: str) -> pd.DataFrame:
    info = DATABASES[domain_key]
    conn = get_domain_connection(domain_key)
    try:
        return pd.read_sql_query(f"SELECT * FROM {info['table']}", conn)
    finally:
        conn.close()


def add_row(domain_key: str, row_dict: dict):
    info = DATABASES[domain_key]
    cols = list(row_dict.keys())
    placeholders = ", ".join(["?"] * len(cols))
    col_sql = ", ".join(cols)
    values = [row_dict[c] for c in cols]
    conn = get_domain_connection(domain_key)
    try:
        conn.execute(
            f"INSERT INTO {info['table']} ({col_sql}) VALUES ({placeholders})",
            values,
        )
        conn.commit()
        return True, "Row added."
    except Exception as e:
        return False, str(e)
    finally:
        conn.close()


def delete_row(domain_key: str, record_id: str):
    info = DATABASES[domain_key]
    id_col = info["id_col"]
    conn = get_domain_connection(domain_key)
    try:
        conn.execute(f"DELETE FROM {info['table']} WHERE {id_col} = ?", (record_id,))
        conn.commit()
        return True, f"Deleted {record_id}."
    except Exception as e:
        return False, str(e)
    finally:
        conn.close()
