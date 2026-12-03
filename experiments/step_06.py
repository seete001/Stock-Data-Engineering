##############################The code from step 2##############################
from openpyxl import load_workbook;workbook = load_workbook("Market_Data.xlsx", read_only=True, data_only=True);worksheet = workbook["Market_Data"];import json
################################################################################

headers = next(worksheet.iter_rows(min_row=1, max_row=1, values_only=True))
#isin symbol name 896 jhkds

for row in worksheet.iter_rows(min_row=3, max_row=20, values_only=True):
    isin = row[0]
    symbol = row[1]
    stock_name = row[2]

    # \t causes a tab = 4 spaces.
    # f"" lets us print the variables inside strings  
    print(f"ISIN: {isin}\tSymbol: {symbol}\tStock: {stock_name}: ")
    for column in range(3, 6):
        cell = row[column]
        if cell is None:
            continue
        data = json.loads(cell)

        open_price = data["open"]
        close_price = data["close"]
        date = headers[column]

        print(f"{date} -> open: {open_price}, close: {close_price}")
    print("*"*80)
