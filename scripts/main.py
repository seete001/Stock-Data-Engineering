from scripts.db_init import db_initialize
from scripts.extractOpenClose import saving_ohlc_in_excel
from scripts.validation_percentage import validate
from scripts.saveToDb import save_to_db
from diagrams.diagram import draw

def main():
    print("\n\nScript starts ...")
    try:
        db_initialize()
        print("DB initialized")

        saving_ohlc_in_excel()
        print("OHLC saved...")
        
        validate()
        print("validated successfully...")

        save_to_db()
        print("Data saved to DB")

        draw("IRO1VLMT0001")
        print("HTML saved...")


    except:
        raise RuntimeError("Sth went wrong")
    
    finally:
        print("All completed\n\n")

if __name__ == "__main__":
    main()