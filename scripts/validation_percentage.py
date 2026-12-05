from config import RAWDATA_DIR, INPUT_FILE

from openpyxl import load_workbook      # For loading excel with python
import json                             # To load the json format
def validate():
    print("Calculating the number of days where opening and closing price is the same...")

    # Opening the file as read only
    workbook = load_workbook(RAWDATA_DIR / INPUT_FILE, read_only=True, data_only=True)
    worksheet = workbook["Market_Data"]

    # marking second row as headers
    headers = next(worksheet.iter_rows(min_row=2, max_row=2, values_only=True))


    total_number_of_data = 0    # Total number of data
    same_open_close = 0         # Number of days where open and close price are the same


    for row in worksheet.iter_rows(min_row=3,values_only=True): # First loop goes over each row which is each stock
        for column in range(3, len(row)):   # Second loop goes over each column which is the date
            cell = row[column]

            if cell is None: # Skipping the cell if there is no data
                continue

            data = json.loads(cell) # Loads the json

            if data is None:    # Skip if there is no data
                continue

            open = data["open"]
            close = data["close"]

            if open is None or close is None:   # Skip if there is no closing or opening price
                continue
            

            # Till here we have checked that there exist data in the cell and 
            # opening and closing price

            total_number_of_data += 1   # So we increment the total number of data

            # If the open price and close price are the same we increment the number of that
            if open == close:   
                same_open_close += 1

    workbook.close() # We close the workbook

    # We are done, then we calculate the percentage of targeted value
    validation_percentage = same_open_close / total_number_of_data * 100


    # Just printing the results we got

    print(f"Data Frame : {total_number_of_data}")
    print(f"Number of Same opening and closing on a day: {same_open_close}")
    print(f"{round(validation_percentage, 3)}% of Data has same opening and closing price")
    print("Seccefully finished")
