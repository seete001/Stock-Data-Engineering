# So we are going to print the numbers in the matrice "numbres"
# Then we will do the same thing with sheets in tables

#                 1 2 3
#                 4 5 6     This is a matrice or a table
#                 7 8 9     We wanna go through each element

numbers = [
    [1, 2, 3], 
    [4, 5, 6], 
    [7, 8, 9]
    ]

for row in numbers:
    # First row is [1, 2, 3] second row is [4, 5, 6] and ...
    for column in range(len(row)):
        # in first loop we are taking [1, 2, 3] out and the length of it is 3
        # So column is a variable which is from 0 to 3 exclusive -> 0, 1, 2
        # Then still in first loop, meaning first row and column is 0 -> number 1 in matrice
        print(row[column], end=" ")
    print()


##############################The code from step 1##########################################################################################
from openpyxl import load_workbook;workbook = load_workbook("Market_Data.xlsx", read_only=True, data_only=True);worksheet = workbook["Market_Data"]
############################################################################################################################################

    #       The table is like that headers are dates going from 2000 till now
    #       Rows are containing first thrree of them isin, symbol and names
    #       then the values instead of numbers in json format
    #  
    #       ######       1380-01-01   1380-01-02  1380-01-03  1380-01-04   
    #       Amazon         64,21        12,32       11,2        23,5
    #       Nvidia          12,3        76,2         50           0
    


# Due to the huge number of Data i wanna go through first 20 rows and just 6 first columns
# Meaning first 20 Companies and just 6 Days ahead

for row in worksheet.iter_rows(max_row=20, values_only=True): # First loop goes over each row which is each stock
    for column in range(6):   #  Second loop goes over each column which is the date
        
        #                               ____________
        # Cell is for example this ->   |_ _64.21__|
        #                     Instead of 64.21 there should be json format
        cell = row[column]
        print(cell, end=" ")
    print()