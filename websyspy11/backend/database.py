import sqlite3
from contextlib import contextmanager
from config import settings

@contextmanager
def get_db():
    conn = sqlite3.connect(settings.DATABASE_URL)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def dict_factory(cursor, row):
    d = {}
    for idx, col in enumerate(cursor.description):
        d[col[0]] = row[idx]
    return d

def execute_query(query, params=None, fetch=True):
    with get_db() as conn:
        conn.row_factory = dict_factory
        cursor = conn.cursor()
        cursor.execute(query, params or ())
        if fetch:
            return cursor.fetchall()
        return cursor.lastrowid

def execute_update(query, params=None):
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute(query, params or ())
        return cursor.rowcount
