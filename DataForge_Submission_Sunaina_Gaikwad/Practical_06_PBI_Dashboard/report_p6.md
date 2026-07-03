# Practical 06: Power BI Sales Performance Dashboard

## 1. Problem Statement
The objective of this practical is to design and develop an interactive business intelligence dashboard using Power BI to visualize sales performance metrics. The dashboard must enable stakeholders to explore data dynamically, identify key sales trends, and make data-driven decisions based on regional and temporal filters.

## 2. Concept Elaborated
This dashboard utilizes Power BI's data visualization capabilities to transform raw sales data into actionable insights. It employs Key Performance Indicators (KPIs) for top-level summaries, complemented by trend, categorical, proportional, and ranked visual analyses. Data Analysis Expressions (DAX) were strategically used to calculate distinct counts (e.g., Total Customers and Total Products) to bypass default summarization limitations. Interactive slicers were implemented to allow cross-filtering, empowering users to seamlessly view specific subsets of the data.

## 3. Execution Steps
1. **KPI Cards Configuration:** Created four summary cards positioned at the top of the dashboard for immediate visibility: Total Sales (2.26M), Order Count (5K), Total Customers (793 - calculated using DAX `DISTINCTCOUNT`), and Total Products (2K - calculated using DAX `DISTINCTCOUNT`).
2. **Data Visualizations Setup:** Built four distinct charts to analyze different dimensions:
    * Line Chart: Total Sales by Year (Trend Analysis)
    * Stacked Column Chart: Total Sales by Category (Category Comparison)
    * Donut Chart: Total Sales by Segment (Proportional View)
    * Clustered Bar Chart: Total Sales by Sub-Category, sorted in descending order (Outlier/Ranking View).
3. **Canvas Layout Formatting:** Adjusted the dashboard canvas height to a custom 1200px to ensure a clean, professional, and non-overlapping layout for all visual elements.
4. **Interactivity Implementation:** Added two Dropdown Slicers for 'Region' and 'Year'. Formatted the slicer header and value font sizes to ensure user readability.
5. **Final Polish:** Inserted a centralized text box titled "Sales Performance Dashboard" to establish context.

## 4. Explicit Answers to Guide Questions
* **What is the dashboard’s main business message?** 
The dashboard highlights an overall upward sales trajectory over time, demonstrating that the Consumer segment and the Technology category are the primary drivers of the organization's revenue.
* **Which filter changes the story most strongly?** 
The **'Region'** filter alters the story most significantly. Switching between different regions dynamically shifts which specific Sub-Categories are the top and bottom performers, revealing that consumer purchasing behavior is highly dependent on location.
* **What would you improve if you had one more day?** 
Given more time, I would add drill-through capabilities to the visual charts, allowing users to click on a specific Category or Region to see the individual transactions driving those numbers. I would also add conditional formatting (colors) to the KPI cards to indicate positive or negative growth compared to the previous year.

## 5. Final Conclusion
The execution of this practical successfully transformed a raw dataset into a dynamic, user-friendly dashboard. By effectively utilizing DAX measures for precise calculations, selecting appropriate chart types for varied data dimensions, and configuring intuitive slicers, the final product provides a highly functional and professional tool for immediate business performance analysis.
