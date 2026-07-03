# Practical 9: Exploratory Data Analysis (EDA) Tables & Insights Report

## 1. Problem Statement
While clean, row-level data is essential for machine learning, it is too granular for immediate business decision-making. Looking at 9,800 individual transactions does not reveal overall trends, best-performing regions, or VIP customers. The objective of this practical was to aggregate, summarize, and rank the cleaned dataset to extract high-level business intelligence and statistical summaries.

## 2. Concept Elaborated: Tabular Aggregation & Grouping
Exploratory Data Analysis (EDA) often begins with tabular summaries before moving to visual charts. The core concept here is **Data Aggregation**. By using Pandas methods like `.describe()` for descriptive statistics and `.groupby()` for categorical roll-ups, we compress thousands of rows into highly concentrated, readable tables. This allows stakeholders to immediately grasp dataset health and operational performance.

## 3. Execution Steps
We executed a tabular EDA pipeline resulting in multiple targeted CSV outputs:

| Action Taken | Pandas Method | Output Generated | Business Value |
| :--- | :--- | :--- | :--- |
| **Statistical Profiling** | `.describe().T` | `numeric_summary.csv` | Establishes baselines for numerical data (mean, std, min, max). |
| **Completeness Check** | `.isna().mean() * 100` | `missing_percent.csv` | Mathematically verifies that our previous data cleaning was successful. |
| **Categorical Grouping** | `.groupby().sum()` | `group_sales_by_*.csv` | (4 Tables) Breaks down revenue by Region, Category, Segment, and Ship Mode. |
| **Rankings** | `.sort_values().head(10)` | `rank_top/bottom_10.csv` | Isolates the absolute best and worst performing customers for targeted action. |

## 4. Guide Questions & Statistical Insights
*As required by the practical, here are 5 actionable insight sentences derived directly from the generated tables:*

1. **Insight 1:** The `numeric_summary.csv` table reveals the average transaction values and the overall spread of our numeric data, helping us understand typical order sizes and detect statistical outliers.
2. **Insight 2:** The `missing_percent.csv` table confirms the data completeness across all columns (showing 0.0% missing), officially verifying that our Practical 8 cleaning efforts were successful.
3. **Insight 3:** By analyzing the grouped table for `sales_by_category`, we can immediately identify which product categories generate the highest total revenue for the business.
4. **Insight 4:** The grouped table for `orders_by_segment` highlights which customer demographic (e.g., Consumer vs. Corporate) places the most frequent and valuable orders.
5. **Insight 5:** The `top_10_customers` ranking table clearly identifies our most valuable buyers, providing actionable data for the marketing team to launch targeted VIP loyalty campaigns.

## 5. Final Conclusion
This practical successfully demonstrated how to bridge the gap between raw data and actionable intelligence. By generating these specific summary files, we have provided stakeholders with immediate, tabular visibility into the dataset's structural health, sales performance, and customer value distribution. These aggregated tables now serve as the perfect foundation for building visual dashboards in the final phase of the project.
