# Practical 5: Power BI Model, Measures and KPI Logic

## 1. Problem Statement
In data analytics, raw data is often insufficient for business decision-making. The problem addressed in this practical is the translation of raw transactional data into meaningful business insights. The objective was to construct a robust Power BI data model by implementing effective business logic via Data Analysis Expressions (DAX). This process ensures that the reports generated are not only visually informative but also mathematically accurate and performant.

## 2. Concept Elaborated
The fundamental concept explored is "DAX Thinking," which requires a shift from row-based spreadsheet logic to aggregate-based data modeling. 
* **Calculated Columns:** These act as static components of a table. They are computed during the data refresh process and stored physically within the model, consuming significant memory. They are best used for categorizing or filtering data.
* **Measures:** These are dynamic, aggregate calculations. They are computed on-the-fly at the moment a report visual is rendered. Because they are not stored physically, they allow for high performance even when dealing with millions of rows.
* **DAX Syntax:** By utilizing functions such as `SUM`, `DISTINCTCOUNT`, and `DIVIDE`, we can create a semantic layer that allows business users to interact with complex data through simple, named KPIs.

## 3. Execution Steps
1. **Model Loading:** The cleaned `dataset_raw` from the ETL pipeline was imported into the Power BI environment.
2. **Data Relationship Mapping:** The model was inspected in the "Model View" to ensure that the data structure was flat and ready for aggregation.
3. **Measure Formulation:** DAX formulas were authored to define key business metrics. 
    - `Total Sales`: Implemented using `SUM` to aggregate revenue.
    - `Order Count`: Implemented using `DISTINCTCOUNT` to avoid double-counting orders across line items.
4. **Data Quality Validation:** Upon identifying the absence of a 'Profit' column in the source CSV, the implementation plan was adjusted to ensure the integrity of the model, specifically omitting dependent measures that would otherwise return errors.
5. **Final Review:** The measures were validated against the dataset to ensure they returned expected, consistent results.

## 4. Explicit Answers to Guide Questions
* **What is the difference between a column and a measure?**
  The difference is primarily in storage and evaluation time. A calculated column is computed at the data load stage and adds to the model's physical size. It is best used for row-level attributes. A measure is a virtual calculation that is evaluated at query time based on the specific filters and slicers applied to the report. Measures are superior for numerical KPIs as they do not inflate the file size and provide real-time accuracy.

* **Which KPI would you put on top of the dashboard and why?**
  'Total Sales' is the most critical KPI for the dashboard header. As a primary performance metric, it provides an immediate "pulse check" on business health. Executives require an instant, high-level overview of revenue generation before proceeding to granular analyses such as regional performance or product category breakdown.

## 5. Final Conclusion
Practical 5 has demonstrated that an effective dashboard is built upon a sound data model. While ETL processes (cleaning data) provide the foundation, DAX measures provide the intelligence. Through this exercise, I have learned the importance of assessing data availability, recognizing that business logic is constrained by source data, and understanding the architectural differences between columns and measures. The resulting model serves as a scalable, efficient base for executive-level reporting.