# We noticed while looping over datas that we had a lot of None values,
# which we can skip using an if-statement, we say if there is not a value
# in that cell, just skip the cell, no need to print it

#       ######       1380-01-01   1380-01-02  1380-01-03  1380-01-04   
#       Amazon         64,21        None        11,2        23,5
#       Nvidia          None        76,2         50           0
 
#  We do not need to print the nvidia value on 1380-01-01 which is None


##############################The code from step 2##############################
from openpyxl import load_workbook;workbook = load_workbook("Market_Data.xlsx", read_only=True, data_only=True);worksheet = workbook["Market_Data"];
################################################################################

for row in worksheet.iter_rows(max_row=20, values_only=True):
    for column in range(6):
        cell = row[column]
        if cell is None:
            continue
        print(cell, end=" ")
    print()

# Now you can see that you got no None result
# continue is a keyword used in most of the programming languages
# if you use it in a loop it will break the loop and go for next round,
# and will skip the rest of the code in the current round
# if the data in 1380-01-01 is None we skip it and go for next day