# For loading excel with python. This is a library lets us work with excel files
from openpyxl import load_workbook

# Opening the file as read only
workbook = load_workbook("Market_Data.xlsx", read_only=True, data_only=True)

# Extracting the first sheet
worksheet = workbook["Market_Data"]

# Closing the worksheet that we just opened above
workbook.close()
