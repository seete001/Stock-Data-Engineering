from scripts.workbook import get_wb

try:
    wb = get_wb()
    wb.close()
    print("Workbook is good")
except:
    raise SystemError("Could not open workbook")