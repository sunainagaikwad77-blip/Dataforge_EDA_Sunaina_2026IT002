# Report P1: Data Acquisition and Structural Cleaning

## 1. Problem Statement
This project focuses on building a clean and reliable data pipeline for the Superstore retail sales dataset. The objective is to organize the raw CSV file so that it can be used accurately for analysis and reporting.

## 2. Concept Elaborated
- Data Acquisition: The process of collecting and importing raw data from its source into a working environment.
- Data Dictionary: A structured reference that explains each column’s name, data type, and meaning.
- Structural Cleaning: The process of reviewing and correcting the dataset’s format, column consistency, and data types before analysis.

## 3. Execution Steps
1. Set up the project folder structure for storing raw data, cleaned data, and analysis files.
2. Placed the raw Superstore CSV file in 01_data/raw/ for data acquisition.
3. Reviewed the CSV structure and column names directly in VS Code to understand the dataset.
4. Prepared the dataset for structural cleaning and further validation in Excel.

## 4. Explicit Answers to Guide Questions
- What is one row in this dataset representing?  
  One row represents a single line item or product within a customer’s order transaction.

- Which columns look numerical, categorical, and date/time?  
  - Numerical: Row ID, Postal Code, Sales  
  - Categorical: Order ID, Ship Mode, Customer ID, Customer Name, Segment, Country, City, State, Region, Product ID, Category, Sub-Category, Product Name  
  - Date/Time: Order Date, Ship Date

- What can go wrong if a team starts analysis without a data dictionary?  
  Without a data dictionary, team members may misunderstand the meaning of columns, confuse identifiers with measures, or misuse categorical and numerical fields. This can lead to poor analysis, incorrect joins, and unreliable business conclusions.

## 5. Final Conclusion
The dataset is now organized and prepared for Exploratory Data Analysis (EDA).
