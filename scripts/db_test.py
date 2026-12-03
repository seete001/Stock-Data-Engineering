from scripts.db_connection import db_get_connection

conn = db_get_connection()

print(conn.execute("SELECT COUNT(*) FROM stocks").fetchone())
print(conn.execute("SELECT COUNT(*) FROM ohlc").fetchone())
print(conn.execute("SELECT COUNT(*) FROM trading_stats").fetchone())

print(conn.execute("""
    SELECT *
    FROM stocks
    ORDER BY isin 
    LIMIT 10
""").fetchdf())

print(conn.execute("""
    SELECT *
    FROM ohlc
    ORDER BY date DESC
    LIMIT 10
""").fetchdf())

print(conn.execute("""
    SELECT *
    FROM trading_stats
    ORDER BY isin DESC
    LIMIT 10
""").fetchdf())