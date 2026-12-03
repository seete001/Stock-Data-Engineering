
from pathlib import Path

ROOT = Path(__file__).resolve().parent

DATADIR = ROOT / "data"

RAWDATA_DIR = DATADIR / "raw"
PROCESSED_DATA_DIR = DATADIR / "processed"

DATABASE_DIR = ROOT / "database"

DATABASE_FILE = DATABASE_DIR / "stocks.duckdb"

INPUT_FILE = RAWDATA_DIR / "Market_Data.xlsx"
OUTPUT_FILE = PROCESSED_DATA_DIR / "open_close_wide.xlsx"

