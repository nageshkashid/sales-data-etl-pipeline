
# Sales Data ETL Pipeline

## Project Overview

This project implements a basic **ETL (Extract, Transform, Load) pipeline** using Python, Pandas, SQLAlchemy, PyMySQL, and MySQL.

The pipeline extracts raw sales data from a CSV file, cleans and transforms the data, generates a transformed CSV file, and loads the processed data into a MySQL database.

## ETL Architecture

Raw Sales CSV
      |
      v
   Extract
 extract.py
      |
      v
 Raw DataFrame
      |
      v
  Transform
 transform.py
      |
      +--------------------+
      |                    |
      v                    v
Transformed CSV          Clean DataFrame
      |                    |
      |                    v
      |                  Load
      |                load.py
      |                    |
      |                    v
      |                  MySQL
      |                    |
      |                    v
      |               sales_db.sales
      |
      v
transformed_sales.csv
```

## Technologies Used

* Python - ETL programming
* Pandas - Data extraction and transformation
* MySQL - Database
* SQLAlchemy - Database connection and data loading
* PyMySQL - MySQL database driver
* SQL - Data analysis and verification
* Git - Version control
* GitHub - Project repository

## Dataset

The project uses a sales dataset containing 100 records and 14 original columns.

### Original Columns

Region
Country
Item Type
Sales Channel
Order Priority
Order Date
Order ID
Ship Date
Units Sold
Unit Price
Unit Cost
Total Revenue
Total Cost
Total Profit

During the transformation process, an additional column is created:

Shipping_Days

The final transformed dataset therefore contains 15 columns.

## Project Structure

Sales Data ETL Pipeline/
│
├── data/
│   ├── raw_sales.csv
│   └── transformed_sales.csv
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
│
├── sql/
│   └── analysis_queries.sql
│
├── .gitignore
├── README.md
└── requirements.txt
```

## ETL Process

### 1. Extract

The `extract.py` module extracts data from the raw CSV file using Pandas.

It:

* Reads `raw_sales.csv`
* Loads the data into a Pandas DataFrame
* Reports the number of extracted records
* Handles file-reading errors

Example output:
Extracted 100 records

### 2. Transform

The `transform.py` module cleans and transforms the extracted DataFrame.

The transformation process includes:

* Removing duplicate records
* Removing completely empty rows
* Cleaning column names
* Converting `Order Date` to datetime
* Converting `Ship Date` to datetime
* Converting numeric columns to appropriate numeric data types
* Removing records with missing important values
* Calculating `Shipping_Days`

The transformation increases the dataset from:

100 rows × 14 columns

to:

100 rows × 15 columns

The transformed data is saved as:

data/transformed_sales.csv

### 3. Load

The `load.py` module loads the transformed data into MySQL using SQLAlchemy and PyMySQL.

The data is stored in:


Database: sales_db
Table: sales


Example output:

Extracted 100 records
Transformed 100 records
Loaded 100 records into 'sales' table

## SQL Analysis

The `sql/analysis_queries.sql` file contains SQL queries for analyzing and verifying the loaded data.

Examples include:

* Checking total records
* Calculating total revenue
* Calculating total profit
* Revenue by region
* Profit by region
* Sales by item type
* Sales by sales channel
* Average shipping time
* Identifying highest-profit orders

Example:
SELECT
    Region,
    SUM(Total_Revenue) AS revenue
FROM sales
GROUP BY Region
ORDER BY revenue DESC;

## Database Setup

Create the MySQL database:

CREATE DATABASE sales_db;

Verify it:

SHOW DATABASES;

After running the ETL pipeline, verify the loaded records:

USE sales_db;

SELECT COUNT(*) FROM sales;

Expected result:

100

View the loaded data:

SELECT * FROM sales LIMIT 10;

## Installation

### 1. Clone the repository

git clone <your-github-repository-url>

### 2. Navigate to the project

cd "Sales Data ETL Pipeline"


### 3. Create a virtual environment

python -m venv venv

### 4. Activate the virtual environment

For Windows:

venv\Scripts\activate


### 5. Install dependencies

pip install -r requirements.txt

## Running the Pipeline

### Extract

python src\extract.py


### Transform

python src\transform.py


This generates:

data/transformed_sales.csv


### Load


python src\load.py


The processed data is then loaded into:

sales_db.sales


## Database Configuration

The MySQL connection is configured in `load.py`.

The connection contains:


Username
Password
Host
Port
Database


Example format:

mysql+pymysql://username:password@localhost:3306/sales_db

Do not commit real database credentials to GitHub.

For production or public repositories, database credentials should be stored in environment variables such as `.env`.

## `.gitignore`

The project ignores sensitive and unnecessary files such as:

venv/
.venv/
__pycache__/
*.pyc
.env
.vscode/
.ipynb_checkpoints/
data/transformed_sales.csv

The transformed CSV is generated by the pipeline and does not need to be stored in the repository.

## Key Learning Outcomes

This project demonstrates practical understanding of:

* ETL pipeline architecture
* Python programming
* Pandas
* CSV data processing
* Data cleaning
* Data type conversion
* Data validation
* Derived columns
* MySQL
* SQL
* SQLAlchemy
* PyMySQL
* Git and GitHub
* Basic database integration

## Future Improvements

Possible improvements include:

* Store database credentials using environment variables
* Add structured logging
* Add automated data-quality checks
* Add incremental data loading
* Add error logging
* Schedule the pipeline using Apache Airflow
* Add a Power BI dashboard
* Add cloud storage
* Deploy the pipeline to a cloud platform

## Project Result

The completed pipeline successfully processes 100 sales records, transforms the original 14-column dataset into a 15-column dataset, generates a transformed CSV file, and loads the processed data into a MySQL database.

CSV
 ↓
Extract
 ↓
Transform
 ↓
15-column cleaned dataset
 ↓
transformed_sales.csv
 ↓
Load
 ↓
MySQL


