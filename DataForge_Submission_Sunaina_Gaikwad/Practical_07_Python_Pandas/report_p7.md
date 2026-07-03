# Practical 7: Exploratory Data Analysis & Schema Auditing

## 1. Problem Statement
In real-world data science, raw datasets are rarely ready for immediate analysis. They often contain hidden inconsistencies, missing values, and incorrect data types. The objective of this practical was to perform an initial audit on a raw dataset to understand its structural integrity, identify data quality issues, and document the "schema" (the roadmap) of the data before proceeding to advanced cleaning or feature engineering.

## 2. Concept Elaborated: The Importance of Schema
A "Schema Audit" is the diagnostic stage of data analysis. By examining the data types (e.g., int64 vs. object), detecting null values, and assessing cardinality (unique counts), we ensure that our data pipelines are robust. Using the **Pandas** library, we transform raw, unstructured CSV files into a structured DataFrame. This allows us to programmatically inspect the "skeleton" of the data rather than guessing at its contents. 

## 3. Execution Steps
1. **Environment Setup:** Configured a Python virtual environment (`.venv`) to isolate dependencies and avoid system path conflicts.
2. **Library Installation:** Installed essential data science packages, including `pandas` for data manipulation.
3. **Data Ingestion:** Loaded the raw dataset using `pd.read_csv()`, ensuring correct file paths.
4. **Schema Generation:** Iterated through dataset columns to aggregate critical metadata (Data types, Null counts, Unique values, and Sample data).
5. **Data Export:** Exported the resulting audit to a structured `schema_audit.csv` file, providing a clean record for future cleaning stages.

## 4. Guide Questions
* **Q: Why is it necessary to audit a schema before cleaning?**
  * **A:** Auditing prevents "garbage-in-garbage-out" errors. Identifying data types early prevents calculation errors (e.g., treating a date as a string), and finding missing values early tells us exactly which rows need intervention.
* **Q: What is the benefit of exporting the schema audit to a CSV?**
  * **A:** It creates a documented baseline. Having a CSV report of the schema allows data teams to track data lineage and communicate quality issues to stakeholders without needing to run the full code every time.
* **Q: How does `df.isna().sum()` help in EDA?**
  * **A:** It provides a quantitative view of data sparsity, allowing the analyst to decide between dropping columns, imputing values, or investigating why data collection failed for specific variables.

## 5. Final Conclusion
This practical successfully demonstrated that data analysis begins long before building models; it begins with understanding the data’s foundation. By generating a schema audit, we transformed a raw, opaque dataset into an organized information asset. This audit serves as the blueprint for all subsequent cleaning and feature engineering tasks, ensuring high-quality outputs for the remaining sprint objectives.
