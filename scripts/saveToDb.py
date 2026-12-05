from scripts.workbook import get_wb
from scripts.db_connection import db_get_connection

from tqdm import tqdm
import json
import time


BATCH_SIZE = 1000


def save_to_db():

    start_time = time.perf_counter()

    print("Extracting data from file...")

    wb = get_wb()
    conn = db_get_connection()

    ohlc_rows = []
    stock_stats = []

    total_ohlc = 0
    total_stats = 0
    total_skipped = 0

    try:

        ws = wb["Market_Data"]

        headers = next(
            ws.iter_rows(
                min_row=1,
                max_row=1,
                values_only=True
            )
        )

        total_stocks = ws.max_row - 2

        for row in tqdm(
            ws.iter_rows(min_row=3, values_only=True),
            total=total_stocks,
            desc="Processing stocks",
            unit="stock"
        ):

            isin, symbol, name = row[:3]

            if not isin:
                continue

            # Insert stock information first
            conn.execute("""
                INSERT INTO stocks (isin, stock_name, symbol)
                VALUES (?, ?, ?)
                ON CONFLICT (isin) DO NOTHING
            """, (isin, name, symbol))

            # Process each date
            for col in range(3, len(headers)):

                cell = row[col]
                date = headers[col]

                if not cell or not date:
                    total_skipped += 1
                    continue

                try:
                    data = json.loads(cell)

                except (json.JSONDecodeError, TypeError):
                    total_skipped += 1
                    continue

                if not isinstance(data, dict) or not data:
                    total_skipped += 1
                    continue

                open_price = data.get("open")
                close_price = data.get("close")
                high = data.get("high")
                low = data.get("low")

                volume = data.get("volume")
                value = data.get("value")
                number_of_trades = data.get("numberOfTrades")
                marketcap = data.get("marketcap")
                adjusting_coef = data.get("adjustingCoef")

                # Require valid OHLC prices
                if open_price is None or close_price is None:
                    total_skipped += 1
                    continue

                # Collect OHLC data
                ohlc_rows.append((
                    date,
                    isin,
                    open_price,
                    high,
                    low,
                    close_price
                ))

                # Collect trading statistics
                stock_stats.append((
                    isin,
                    date,
                    volume,
                    value,
                    number_of_trades,
                    marketcap,
                    adjusting_coef
                ))

                # Insert OHLC batch
                if len(ohlc_rows) >= BATCH_SIZE:

                    conn.executemany("""
                        INSERT INTO ohlc
                        (date, isin, open, high, low, close)
                        VALUES (?, ?, ?, ?, ?, ?)
                    """, ohlc_rows)

                    total_ohlc += len(ohlc_rows)
                    ohlc_rows.clear()

                # Insert statistics batch
                if len(stock_stats) >= BATCH_SIZE:

                    conn.executemany("""
                        INSERT INTO trading_stats
                        (isin, date, volume, value,
                         number_of_trades, marketcap, adjusting_coef)
                        VALUES (?, ?, ?, ?, ?, ?, ?)
                    """, stock_stats)

                    total_stats += len(stock_stats)
                    stock_stats.clear()

        # Insert remaining OHLC records
        if ohlc_rows:

            conn.executemany("""
                INSERT INTO ohlc
                (date, isin, open, high, low, close)
                VALUES (?, ?, ?, ?, ?, ?)
            """, ohlc_rows)

            total_ohlc += len(ohlc_rows)

        # Insert remaining statistics
        if stock_stats:

            conn.executemany("""
                INSERT INTO trading_stats
                (isin, date, volume, value,
                 number_of_trades, marketcap, adjusting_coef)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, stock_stats)

            total_stats += len(stock_stats)

    finally:

        wb.close()
        conn.close()

    elapsed = time.perf_counter() - start_time

    print("\n========== EXTRACTION COMPLETE ==========")
    print(f"OHLC records inserted:       {total_ohlc:,}")
    print(f"Trading stats inserted:      {total_stats:,}")
    print(f"Skipped cells:               {total_skipped:,}")
    print(f"Elapsed time:                {elapsed:.2f} seconds")
    print("=========================================")


if __name__ == "__main__":
    save_to_db()
