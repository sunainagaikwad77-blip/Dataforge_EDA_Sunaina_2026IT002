# Practical 8: Data Cleaning & Feature Engineering Report

## 1. Problem Statement
Raw datasets frequently arrive in an unrefined state, containing duplicates, missing values, inconsistent formats, and unstructured data points. Such "dirty" data poses a significant risk to analytical accuracy. The objective of this practical was to transform raw data into a clean, model-ready format, ensuring data integrity while engineering new features to extract deeper business insights.

## 2. Execution Steps & Concept Elaborated
Data cleaning is the process of detecting and correcting corrupt or inaccurate records. The core concept involves converting raw data into a reliable foundation for decision-making. We executed this pipeline using Pandas through the following framework:

### Data Cleaning Audit Table
| Action Taken | Target Data | Strategy Applied | Goal / Benefit |
| :--- | :--- | :--- | :--- |
| **Deduplication** | Entire Dataset | `.drop_duplicates()` | Ensures every transaction is unique, preventing double-counting in revenue. |
| **Formatting** | `Order Date` | `.to_datetime(errors='coerce')` | Standardized date strings into searchable, chronological objects. |
| **Imputation** | Categorical Nulls | Filled with `'Unknown'` | Retains the row data without guessing the customer's missing category. |
| **Imputation** | Numeric Nulls | Filled with `.median()` | Patches gaps in data while resisting the pull of extreme outliers. |

### Feature Engineering Summary Table
| Engineered Feature | Derived From | Business Value |
| :--- | :--- | :--- |
| **`Order_Year`** | `Order Date` | Enables Year-Over-Year (YoY) performance tracking. |
| **`Order_Month`** | `Order Date` | Enables seasonality analysis (e.g., finding holiday sales spikes). |
| **`is_high_sales`** | `Sales` | Segments transactions into high/low value for targeted marketing. |

## 3. Guide Questions & Insights

**Q: What cleaning decision could affect business conclusions?**
* **A:** The decision to impute missing numeric values using the median is the most critical. While it maintains dataset size, it can artificially lower the variance of the data. If the business relies on this data to understand volatility or risk, masking these gaps with the median might create a false sense of stability, potentially leading to underestimating operational risks.

**Q: Which engineered feature is most useful and why?**
* **A:** The `Order_Year` and `Order_Month` features are the most valuable. Without these, the dataset is a static snapshot. By engineering these temporal features, we enable **time-series analysis**. This allows the business to perform trend analysis, identify seasonal purchase spikes, and measure year-over-year growth, which are absolutely essential for strategic financial planning.

## 4. Final Conclusion
This practical successfully demonstrated that data cleaning is not just a preliminary task, but a strategic one. By systematically addressing data inconsistencies and engineering temporal features, we transformed a raw, opaque dataset into a high-utility asset. The resulting `dataforge_cleaned.csv` is now structurally sound and ready for advanced statistical analysis and machine learning workflows.
