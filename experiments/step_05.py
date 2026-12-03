##############################The code from step 2##############################
from openpyxl import load_workbook;workbook = load_workbook("Market_Data.xlsx", read_only=True, data_only=True);worksheet = workbook["Market_Data"];
################################################################################
import json

# Now we start from column 3 and row 3 that we skip names and dates
# And after that we are gonna try reading open and close price from json:
#                           open -> data["open"]  close -> data["close"]

for row in worksheet.iter_rows(min_row=3, max_row=20, values_only=True):
    for column in range(3, 6):
        cell = row[column]
        if cell is None:
            continue
        data = json.loads(cell)

        open_price = data["open"]
        close_price = data["close"]

        print(open_price, close_price)
    print()

# The problem is that they are very messy, we wanna see at which date which company has what price
# Since we start from row three we skip the Dates which are in first and second rows.
# And also company names, we have to keep track of them: 
#                       next(worksheet.iter_rows(min_row=2, max_row=2, values_only=True))

#              ->       iter_rows is a itrerator in python takes arguments for rows
#              ->       next is a keyword that causes the iterator to iterate one round 

headers = next(worksheet.iter_rows(min_row=2, max_row=2, values_only=True))

# Now headers contain all the Shamsi dates from 1380 to 1405. 
print(headers)


# With this for loop we will print the first 6 items in headers as you see
for i in range(6):
    print(headers[i])