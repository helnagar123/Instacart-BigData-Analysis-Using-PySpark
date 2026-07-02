# Executive Summary

## Project Overview

This project builds a production-style PySpark analytics pipeline for the Instacart Market Basket Analysis dataset. The goal is to transform raw transaction data into a clean, enriched analytical dataset and generate meaningful business insights for product, department, customer, and time-based behavior.

## Dataset Overview

The pipeline uses the Instacart public dataset, which includes:

- orders history
- prior and train order-product interactions
- products metadata
- aisles and departments

## Pipeline Summary

The workflow begins with raw CSV ingestion, followed by schema-based loading, data cleaning, joins, and analytical processing. The final outputs include Parquet storage, CSV summaries, plots, and reports.

## Key KPIs

| KPI | Value |
|---|---:|
| Total Orders | 3,346,083 |
| Total Customers | 206,209 |
| Total Products | 49,684 |
| Total Departments | 21 |
| Average Basket Size | 10.11 |

## Business Insights

- Produce dominates purchase behavior.
- Bananas and organic produce items rank among the most frequently bought products.
- Ordering activity is strongest during daytime hours.
- Customer purchasing behavior is highly concentrated around a small set of frequently purchased items.

## Top Products

The most common products include:

- Banana
- Bag of Organic Bananas
- Organic Strawberries
- Organic Baby Spinach
- Organic Hass Avocado

## Top Departments

The highest-volume departments include:

- Produce
- Dairy Eggs
- Snacks
- Beverages
- Frozen

## Customer Behavior

The analysis highlights that customers tend to repeat purchases across a relatively consistent basket layout, suggesting strong product affinity and recurring shopping habits.

## Basket Analysis

Basket size analysis shows that most orders contain a moderate number of items, with clear concentration around typical weekly grocery baskets.

## Time & Trend Analysis

Time-based analysis reveals that orders peak during regular daytime shopping hours, with noticeable weekly rhythm differences.

## Technologies Used

- Python
- PySpark
- Pandas
- Matplotlib
- Seaborn

## Project Outcomes

The project successfully delivered:

- a reusable analytics pipeline
- a cleaned analytical dataset in Parquet format
- business-ready CSV outputs
- charts and executive-level markdown reports

## Future Improvements

Potential next steps include:

- adding interactive dashboards
- expanding segmentation and recommendation analysis
- introducing automated scheduling and deployment
