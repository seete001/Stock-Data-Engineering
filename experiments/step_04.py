# This is actually what json is -> {key: value} that's it
# We can put values in it like a matrice there is just one difference
# Every value in a json is associated with a key in it which means: 
# You can access the value you want using the key. Example below:


# I have to use different names for variables in python so i will use j_son, js_on, jso_n
# No need for that we can put all of them in just one json but ...

j_son = {20: -2}
print(j_son[20])

js_on = {"I am": "Sepehr", 20: -2}
print(js_on["I am"])

jso_n = {"open": 10, "close": 20}
print(jso_n["open"])
print(jso_n["close"])

print(jso_n)

# These are just python dictionary which are completely the same as json format it has actually json format
# Additionally we have to use "json" library from python to access data in json format in cells
import json

##############################The code from step 2##############################
from openpyxl import load_workbook;workbook = load_workbook("Market_Data.xlsx", read_only=True, data_only=True);worksheet = workbook["Market_Data"];
################################################################################

for row in worksheet.iter_rows(min_row=3, max_row=20, values_only=True):
    for column in range(3, 6):
        cell = row[column]
        if cell is None:
            continue
        
        data = json.loads(cell)
        print(data, end=" ")
    print()

# You encountered an Error which isn't bad at all, life's not gonna end
# That is because python tries to load a json format like {"open": 10, "close": 30} but
# there are also data like "isin" lonely which is not a json format, what we are going to do is
# we are gonna skip the first three columns and first two rows using min_row and range:
#
#                           ISIN ,Symbol , StockName        as Columns
#                           Dates in Gregorian and Shamsi   as rows