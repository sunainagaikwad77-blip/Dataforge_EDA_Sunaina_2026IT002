# Practical 4: Power BI Power Query Cleaning Pipeline

## 1. Problem Statement
The objective of this practical is to transition from manual data cleaning to an automated ETL (Extract, Transform, Load) workflow. Raw data (`dataset_raw.csv`) often contains inconsistencies, formatting issues, or lacks analytical categories. The problem requires building a repeatable, automated data cleaning pipeline using Power BI's Power Query Editor so that future data updates can be processed instantly without manual intervention.

## 2. Concept Elaborated
**Power Query** is a powerful data preparation and transformation engine built into Power BI and Excel. It operates as an ETL tool that connects to various data sources, extracts the data, allows users to apply a series of transformation steps, and loads the structured data into a data model. 

Behind the scenes, Power Query records every user action (like renaming columns, removing errors, or adding conditional logic) as sequential steps written in **M formula language**. Unlike traditional spreadsheet manipulation, Power Query is **non-destructive**; it never alters the original source file. Instead, it creates a structured recipe (a pipeline) that data passes through before entering the report.

## 3. Execution Steps
The following steps were executed to build the cleaning pipeline:
1. **Data Ingestion:** Opened Power BI Desktop and imported `dataset_raw.csv` using the *Get Data* -> *Text/CSV* connector, selecting *Transform Data* to launch the Power Query Editor.
2. **Automated Formatting:** Verified that Power Query automatically applied the "Promoted Headers" and "Changed Type" steps to establish column names and data types (e.g., formatting Row ID as a whole number and Order Date as a date type).
3. **Data Cleansing:** Used the *Reduce Rows* feature to "Remove Errors," ensuring subsequent analyses are not broken by corrupted data rows.
4. **Custom Categorization (Conditional Column):** Added a new conditional column (e.g., "Order Size") via the *Add Column* tab, establishing logic to categorize rows automatically based on numeric thresholds (e.g., if Quantity > 10 then "Large" else "Small").
5. **Date Extraction:** Extracted specific date components (e.g., Year) from the "Order Date" column using the *Date* transformation tool to facilitate time-series reporting.
6. **Code Extraction:** Opened the *Advanced Editor*, copied the generated M code, and saved it locally as `p4_power_query_m_code.txt`.
7. **Finalization:** Clicked *Close & Apply* to load the cleaned data into the Power BI data model and saved the project as `p4_power_query_pipeline.pbix`.

## 4. Explicit Answers to Guide Questions

**Q: How is Power Query different from manual Excel cleaning?**
Power Query is an automated, non-destructive pipeline, whereas manual Excel cleaning is often a destructive, repetitive process. In Excel, a user must manually filter, delete rows, or write formulas directly on the dataset, which alters the original file. If new data arrives, the user must manually repeat every single step. In contrast, Power Query records transformations as a sequential script (M code) without touching the source file. When new data arrives, Power Query simply processes the new data through the saved steps automatically with a single click.

**Q: Which transformation would save time when new CSV data arrives?**
The **Conditional Column** and **Extracted Date Column** transformations provide massive time savings. In a manual workflow, a user would have to manually write and drag down `IF()` and `YEAR()` formulas across thousands of new rows every time a new CSV file is generated. By building these into the Power Query pipeline, the logic is permanently saved. When new CSV data is pointed to the dashboard, pressing "Refresh" instantly categorizes the new orders (Large/Small) and extracts their years without a single keystroke from the analyst.

## 5. Final Conclusion
The implementation of a Power Query cleaning pipeline represents a significant upgrade in data processing efficiency. By shifting from manual spreadsheet edits to automated, M-code-driven transformations, data integrity is preserved, and human error is minimized. The resulting `.pbix` file is now a dynamic model capable of absorbing and instantly cleaning new raw data, providing a robust, reliable foundation for future data visualization and dashboarding.
