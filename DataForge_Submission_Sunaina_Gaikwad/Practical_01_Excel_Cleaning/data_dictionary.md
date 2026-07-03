# Data Dictionary

| Column Name | Data Type | Description |
|---|---|---|
| Row ID | Numerical | Unique sequential identifier assigned to each row in the dataset. |
| Order ID | Categorical | Unique identifier for each customer order, used to group related line items. |
| Order Date | Date/Time | The date on which the order was placed. |
| Ship Date | Date/Time | The date on which the order was shipped to the customer. |
| Ship Mode | Categorical | The shipping service level used for delivery, such as First Class or Standard Class. |
| Customer ID | Categorical | Unique identifier assigned to each customer. |
| Customer Name | Categorical | The name of the customer who placed the order. |
| Segment | Categorical | The customer segment, such as Consumer, Corporate, or Home Office. |
| Country | Categorical | The country where the order was placed or delivered. |
| City | Categorical | The city associated with the delivery address. |
| State | Categorical | The state associated with the delivery address. |
| Postal Code | Numerical | The postal or ZIP code for the delivery location. |
| Region | Categorical | The geographic region associated with the order, such as South, West, or Central. |
| Product ID | Categorical | Unique identifier assigned to each product. |
| Category | Categorical | The broad product category, such as Furniture or Office Supplies. |
| Sub-Category | Categorical | A more specific product grouping within the main category. |
| Product Name | Categorical | The descriptive name of the product sold. |
| Sales | Numerical | The monetary sales value for the order line item. |
