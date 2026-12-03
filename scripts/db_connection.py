from config import DATABASE_FILE, DATABASE_DIR

import duckdb

def db_get_connection():
    try:
        con = duckdb.connect(DATABASE_DIR / DATABASE_FILE)
        return con
    except:
        raise ConnectionError("Could not connect to DB")

    