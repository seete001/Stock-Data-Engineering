from config import INPUT_FILE, OUTPUT_FILE, PROCESSED_DATA_DIR
from openpyxl import load_workbook, Workbook
import json

def saving_ohlc_in_excel():
    print("Saving OHLC in excel file...")
    workbook_read = load_workbook(INPUT_FILE, read_only=True, data_only=True)
    
    worksheet_read = workbook_read["Market_Data"]
    
    worksheet_read.reset_dimensions()
    
    out = Workbook(write_only=True)
    
    out_sheet = out.create_sheet("Data")

    headers = next(worksheet_read.iter_rows(min_row=1, max_row=1, values_only=True))

    out_sheet.append(list(headers))

    total_data_count = 0
    number_of_same_open_close = 0

    for row in worksheet_read.iter_rows(min_row=3, values_only=True):
    
        isin = row[0]
        symbol = row[1]
        stock_name = row[2]
        new_row = [isin, symbol, stock_name]

        for column in range(3, len(headers)):
    
            cell = row[column]

            open_price = close_price = None

            if cell:
                data = json.loads(cell)
                if data:
                    open_price = data["open"]
                    close_price = data["close"]

            if open_price and close_price:
    
                total_data_count += 1
    
                if close_price == open_price:
    
                    number_of_same_open_close += 1
    
                new_row.append(close_price / open_price - 1)
    
            else:
                new_row.append(None)

        out_sheet.append(new_row)

    out.save(PROCESSED_DATA_DIR / OUTPUT_FILE)

    workbook_read.close()
    
    out.close()
    print(f"Data Saved in {OUTPUT_FILE}")


if __name__ == "__main__":
    saving_ohlc_in_excel()

        
