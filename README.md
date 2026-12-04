# Stock Market Data Processing & Analysis
Educational Project — Developed in support of a friend's academic thesis in Iran.

This project explores Python programming, data extraction, data cleaning, validation, transformation, and database management using historical Iranian stock market data.

The primary objective is to take a large Excel dataset containing daily financial information for approximately 900 Iranian companies for around 6000 days which is something about 5 milion data, process it using Python, and make it available in two different formats:

<img width="1184" height="836" alt="Screenshot 2026-12-03 at 17 28 00" src="https://github.com/user-attachments/assets/5c808d5e-3272-4793-8948-c00dfd64ed84" />


- A processed Excel file containing daily stock returns.
- A structured DuckDB database containing the original financial information.

The project also investigates a potential relationship between unchanged opening and closing prices and liquidity conditions in the Iranian stock market.

1. Project Overview

The original dataset contains historical daily financial information for approximately 900 Iranian companies, covering the period from 2000 to 2026.

Each company is identified by:
```
ISIN
Stock symbol
Stock name
```
For each trading day, the dataset contains financial information such as:
```
Opening price
Closing price
Highest price
Lowest price
Trading volume
Trading value
Number of trades
Market capitalization
Adjusting coefficient
```
The original dataset is provided as an Excel workbook, with financial information stored in JSON format inside individual cells.

### Project objectives:

Understand how to work with Excel files using Python.

Extract structured information from JSON-formatted Excel cells.

Calculate daily stock returns.

Clean and validate historical financial data.

Store financial information in a relational database.

Understand primary keys, foreign keys, and relationships between database tables.

Investigate potential liquidity indicators in the Iranian stock market.

2. Project Structure
```text
kiyan/
│
├── config.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── raw/
│   │   └── Market_Data.xlsx
│   │
│   └── processed/
│       └── open_close_wide.xlsx
│
├── database/
│   ├── market.png
│   └── stocks.duckdb
│
├── experiments/
│   ├── step_01.py
│   ├── step_02.py
│   ├── step_03.py
│   ├── step_04.py
│   ├── step_05.py
│   └── step_06.py
│
├── diagrams/
│   ├── stock_history.html
│   └──diagram.py
│
│
└── scripts/
    ├── 01_extract.py
    ├── 02_extract.py
    ├── db_connection.py
    ├── db_init.py
    ├── test.py
    ├── validation_percentage.py
    ├── workbook.py
    └── wk_test.py
```
3. Directory Description

data/

Contains the original and processed datasets.

* raw/

Contains the original Excel workbook:

* Market_Data.xlsx

This workbook includes historical financial information for approximately 900 Iranian companies from 2000 to 2026.

* processed/

Contains the transformed dataset:

* open_close_wide.xlsx

This workbook preserves the original wide-format structure but replaces the JSON financial information with daily stock returns.

The daily return is calculated using:
```text
𝑅𝑡 = 𝐶𝑙𝑜𝑠𝑒(𝑡) / 𝑂𝑝𝑒𝑛(𝑡) − 1

Where:
𝐶𝑙𝑜𝑠𝑒(𝑡)
 represents the closing price.
𝑂𝑝𝑒𝑛(𝑡)
 represents the opening price.
𝑅𝑡
 represents the daily return.
```
The resulting Excel file makes it easier to conduct further financial analysis.

* database/

Contains the DuckDB database and its visual schema.

- stocks.duckdb: Database containing the extracted historical financial information.

- market.png: Database schema illustrating the relationships between tables, primary keys, and foreign keys.

### The database consists of three tables:

<img width="808" height="566" alt="Screenshot 2026-12-04 at 11 52 04" src="https://github.com/user-attachments/assets/a08c8caf-7439-4baf-9971-da69a659c17e" />

1. stocks

Stores basic information about each company.

Column	Description

isin	Unique company identifier (Primary Key)

stock_name	Company name

symbol	Trading symbol

2. ohlc

Stores daily price information.

Column	Description

isin	Company identifier (Foreign Key)

date	Trading date

open	Opening price

high	Highest price

low	    Lowest price

close	Closing price


The combination of isin and date forms the composite primary key.

3. trading_stats

Stores additional daily trading information.

Column	Description

isin	Company identifier (Foreign Key)

date	Trading date

volume	Trading volume

value	Trading value

number_of_trades	Number of transactions

marketcap	Market capitalization

adjusting_coef	Adjusting coefficient

The combination of isin and date forms the composite primary key.

The ohlc and trading_stats tables reference the stocks table through foreign keys.

See the complete database design below:

<img width="797" height="579" alt="market" src="https://github.com/user-attachments/assets/c811a916-c8a9-47ec-9256-937dbe4c41f3" />

* experiments/

Contains six introductory Python exercises developed while learning how to work with the original Excel dataset.

These exercises gradually introduce the concepts required for the final extraction scripts.

### The progression includes:

Opening Excel workbooks using Python.

Understanding rows, columns, and nested loops.

Handling missing values.

Understanding dictionaries and JSON.

Extracting opening and closing prices.

Working with company identifiers, stock names, and trading dates.

These scripts are intended for educational purposes and demonstrate the development process behind the final implementation.

* scripts/

Contains the main implementation of the project.

01_extract.py — Excel Data Transformation

Extracts financial information from the original Excel workbook, calculates daily returns using the opening and closing prices, and saves the results in a new Excel workbook inside data/processed/.

02_extract.py — Database Extraction

Extracts the original financial information and stores it in the DuckDB database.

The script:

Reads the original Excel workbook.

Extracts company information.

Parses JSON-formatted financial data.

Inserts company information into stocks.

Inserts daily price information into ohlc.

Inserts additional trading information into trading_stats.

Uses batch insertion to improve database performance.

Uses tqdm to display processing progress.

db_init.py — Database Initialization

Creates the database tables and their relationships if they do not already exist.

db_connection.py — Database Connection

Provides a reusable function for connecting to the DuckDB database.

workbook.py — Excel Workbook Management

Provides a reusable function for opening the original Excel workbook.

test.py — Database Testing

Checks whether the extracted information has been stored correctly by querying the database.

It prints:

Number of companies.

Number of OHLC records.

Number of trading statistics records.

Sample records from each table.

validation_percentage.py — Data Validation

Calculates how frequently opening and closing prices are identical across the historical dataset.

This provides an initial statistical investigation into unchanged daily prices and their potential relationship with market liquidity.

4. Data Validation and Liquidity Investigation

One of the objectives of this project is to investigate the frequency of trading days where the opening and closing prices of a stock are identical.

The following condition is evaluated:
```text
𝑂𝑝𝑒𝑛(𝑡) = 𝐶𝑙𝑜𝑠𝑒(𝑡)
```
The validation script counts:

Total observations containing valid opening and closing prices.

Number of observations where opening and closing prices are identical.

Percentage of observations with identical opening and closing prices.

The percentage is calculated as:
```text
𝑃 = 𝑁
same open and close
𝑁
valid observations
× 100
Initial results
```
The validation script produced the following results:

Metric	Result

Total valid observations	2,036,466

Identical opening and closing prices	491,674

Percentage	24.143%

Approximately 24.143% of valid observations have identical opening and closing prices.

Why is this interesting?

The Iranian stock market has trading mechanisms that can create buying and selling queues.

For example:

A buying queue can occur when demand exceeds available selling orders at the maximum permitted price.

A selling queue can occur when supply exceeds available buying orders at the minimum permitted price.

Such situations can prevent investors from executing their orders and indicate liquidity constraints.

However, identical opening and closing prices alone do not prove that a stock was in a buying or selling queue. Prices can remain unchanged for other reasons, including low trading activity or limited price movement.

Therefore, this metric should be considered an initial screening indicator rather than a definitive liquidity measure.

Further research could combine this metric with trading volume, trading value, zero-return days, price limits, and order-book information.

Related research and reading
Measuring the Effectiveness of Market Making Activity in Tehran Stock Exchange — Research examining market-making activities and persistent buying and selling queues in the Iranian capital market.
Modelling Order Arrivals at Price Limits Using Hawkes Processes — Research on order queues and trading behaviour under price limits in the Tehran Stock Exchange.
Liquidity Risk and Selling Queues in the Iranian Stock Market — An explanation of selling queues and the difficulty of converting shares into cash in the Iranian market.
The Role of Trading Characteristics in Stock Liquidity in Tehran Stock Exchange — Research discussing different liquidity measures, including zero-return measures and the Amihud illiquidity ratio.

5. Technologies and Libraries

The project uses the following technologies:
```
Technology	Purpose
Python	Main programming language
openpyxl	Reading and writing Excel workbooks
JSON	Parsing financial information
pathlib	Managing project directories and file paths
DuckDB	Relational database management
tqdm	Displaying extraction progress
SQL	Creating tables and querying data
pandas	Displaying database query results
Useful documentation and resources

Python and Data Engineering

Python Official Documentation
Python pathlib Documentation
DuckDB Documentation
SQL Introduction — W3Schools

Excel Processing

openpyxl Official Documentation
openpyxl Tutorial
openpyxl Optimised Modes
```
The optimised modes documentation is particularly useful when working with large Excel files because it explains how to read and write workbooks with lower memory consumption.

Data Engineering and Data Cleaning

Key Practices for the Best Data Quality in Data Engineering — Updated October 2026
A Framework and Evaluation Protocol for Data Quality and Reliability in Data Engineering Pipelines — 2026
Performance and Scalability of Data Cleaning and Preprocessing Tools — 2025
Best Practices for Modern Data Engineering — dbt Labs
6. Installation and Setup
```
Requirements
Python 3
pip
```
A virtual environment (recommended)

Clone or download the project and navigate to its root directory.

Create a virtual environment:
```bash
bash
python -m venv .venv


Activate it on macOS/Linux:


source .venv/bin/activate


On Windows:


.venv\Scripts\activate


Install the dependencies:


pip install -r requirements.txt


The extraction script also uses tqdm. If it is not already included in your requirements, install it using:


pip install tqdm

```
You should also add tqdm to requirements.txt to make the project reproducible.

Dataset setup

Place the original Excel workbook in:

```text
data/raw/Market_Data.xlsx
```

The scripts use the paths defined in config.py to locate the project directories and files.

7. Running the Project

All scripts should be executed from the project root directory.

This project uses Python package-style imports, so execute scripts using the -m flag.

Step 1 — Initialize the database
```bash
python -m scripts.db_init
```

This creates the three database tables:
```
stocks
ohlc
trading_stats
```
Step 2 — Extract and process Excel data
```bash
python -m scripts.01_extract
```

This generates:

```text
data/processed/open_close_wide.xlsx
```
Step 3 — Extract original financial data into DuckDB
```bash
python -m scripts.02_extract
```

This populates the three database tables with historical financial information.

A progress bar is displayed during extraction.

Step 4 — Validate the database
```bash
python -m scripts.test
```

This checks the number of records stored in each table and displays sample records.

Step 5 — Calculate the unchanged-price percentage
```bash
python -m scripts.validation_percentage
```

This calculates the percentage of valid observations where opening and closing prices are identical.

8. Configuration

The project uses config.py to centralise directory and file paths.

This makes it easier to manage file locations without hardcoding absolute paths throughout the project.

The main configuration variables are:
```
python
ROOT
DATADIR
RAWDATA_DIR
PROCESSED_DATA_DIR
DATABASE_DIR

DATABASE_FILE
INPUT_FILE
OUTPUT_FILE

```
The project uses Python's pathlib library to construct paths independently of the operating system.


9. Historical Stock Price Visualization

<img width="2508" height="748" alt="Screenshot 2026-12-03 at 21 28 23" src="https://github.com/user-attachments/assets/43ff33f4-785e-4e12-a5e4-e6f9d9d42365" />


DuckDB: Store and query 25 years of historical daily stock prices.

Pandas: Fetch and prepare stock price data using fetchdf().

Plotly: Create interactive daily stock price charts with zooming, date filtering, and yearly navigation.

HTML: Export charts as standalone interactive HTML files. 

10. Future Improvements

Possible extensions to this project include:

Implementing more comprehensive data-quality checks.

Identifying duplicate records and missing trading dates.

Investigating abnormal financial observations.

Calculating additional financial indicators.

Measuring liquidity using the Amihud illiquidity ratio.

Analysing zero-return days for individual companies.

Investigating buying and selling queues using order-book data.

Developing SQL queries for historical financial analysis.

Building visualisations to compare liquidity across companies and time periods.

Improving extraction performance and database validation.
10. Final Notes

This project was developed as an educational exercise to explore the fundamentals of data engineering through a real-world financial dataset.

It combines introductory Python programming with practical applications of Excel processing, JSON parsing, data transformation, relational database design, SQL, and data validation.

The project also provides an initial foundation for further academic research into liquidity conditions and trading behaviour in the Iranian stock market.

The main goal is not only to process financial data, but also to understand how raw data can be transformed into structured, validated, and analysis-ready information.
