from config import RAWDATA_DIR, INPUT_FILE
from openpyxl import load_workbook, Workbook

def get_wb():
    workbook = load_workbook(RAWDATA_DIR / INPUT_FILE, read_only=True, data_only=True)
    return workbook

