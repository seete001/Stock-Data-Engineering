from config import DATABASE_DIR, DATABASE_FILE

import duckdb

def db_initialize():
    con = duckdb.connect(DATABASE_FILE)

    con.execute("""
        CREATE TABLE IF NOT EXISTS stocks (
            isin       VARCHAR PRIMARY KEY,
            stock_name VARCHAR NOT NULL,
            symbol     VARCHAR
        )
    """)

    con.execute("""
        CREATE TABLE IF NOT EXISTS ohlc (
            isin  VARCHAR NOT NULL REFERENCES stocks(isin),
            date  DATE NOT NULL,
            open  DOUBLE,
            high  DOUBLE,
            low   DOUBLE,
            close DOUBLE,
            PRIMARY KEY (isin, date)
        )
    """)

    con.execute("""
        CREATE TABLE IF NOT EXISTS trading_stats (
            isin             VARCHAR NOT NULL REFERENCES stocks(isin),
            date             DATE NOT NULL,
            volume           DOUBLE,
            value            DOUBLE,
            number_of_trades BIGINT,
            marketcap        DOUBLE,
            adjusting_coef   DOUBLE,
            PRIMARY KEY (isin, date)
        )
    """)

    con.close()
    print("Successfully created tables")

if __name__ == "__main__":
    db_initialize()