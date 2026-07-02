# Technical Project Report

## Cover Title

Instacart Big Data Analysis Using PySpark

## Project Description

This project implements a scalable big data analytics pipeline for the Instacart Market Basket Analysis dataset. It demonstrates the full lifecycle of a data engineering and analytics workflow using Python, Spark, and modern data processing practices.

## Business Problem

Retail and e-commerce organizations need to understand purchasing patterns, basket composition, and product demand to improve merchandising, inventory planning, and customer engagement. This project addresses that need by transforming raw transaction records into actionable business insights.

## Objectives

- ingest and validate large-scale transaction data
- build reusable analytical modules
- produce KPIs and business metrics
- generate visual outputs for interpretation
- create a portfolio-ready project architecture

## Dataset Description

The dataset contains transactional and metadata information related to online grocery ordering behavior, including:

- orders
- products
- departments
- aisles
- prior and train order-product data

## Architecture Overview

The system is organized into ingestion, preprocessing, join, analysis, visualization, and reporting components. Each module is designed to be reusable and independent while still working together in the main pipeline.

## Folder Structure

```text
├── data/
├── docs/
├── notebooks/
├── outputs/
├── src/
├── pipeline.py
└── requirements.txt
```

## Pipeline Workflow

1. Load raw datasets with explicit Spark schemas
2. Clean and standardize fields
3. Join datasets into a unified analytical view
4. Save the result as Parquet
5. Run analytics modules
6. Export CSV and image outputs
7. Generate Markdown reports

## Spark Configuration

The pipeline initializes a local Spark session with tuned memory usage and temporary storage configuration suitable for Windows-based execution.

## Data Cleaning Process

The cleaning process includes:

- dropping duplicate records
- imputing missing values for order gaps
- caching intermediate DataFrames for performance

## Data Integration

The final analytical DataFrame integrates:

- orders
- order products
- products
- departments
- aisles

## Analytical Modules

The analytics modules cover:

- KPI analysis
- product analysis
- department analysis
- customer analysis
- basket analysis
- time analysis
- trend analysis

## KPI Analysis

The KPI module computes totals for orders, customers, products, departments, and average basket size.

## Product Analysis

Product analysis ranks products by purchase count and identifies the most popular items across the catalog.

## Department Analysis

Department analysis calculates purchase contribution percentages and identifies dominant categories.

## Customer Analysis

Customer analysis evaluates order frequency and average basket positioning to identify highly active customers.

## Basket Analysis

Basket analysis measures the distribution of basket sizes across orders.

## Time Analysis

Time analysis measures ordering activity by hour and day of the week.

## Trend Analysis

Trend analysis uses window-based lag and lead functions to observe hourly ordering shifts.

## Window Functions Usage

The project uses Spark window functions such as:

- `row_number()`
- `rank()`
- `dense_rank()`
- `lag()`
- `lead()`

## Data Storage (Parquet)

The final analytical dataset is written to Parquet to provide compact, columnar storage optimized for analytical queries.

## Visualization

The project generates visualizations for:

- top products
- top departments
- hourly order volume
- day-of-week ordering patterns
- basket-size distributions

## Output Files

Generated outputs include:

- CSV summary tables in `outputs/tables/`
- chart images in `outputs/figures/`
- reports in `docs/`

## Performance Optimizations

The implementation uses caching, persistence, and efficient join ordering to reduce unnecessary recomputation.

## Challenges

Key challenges included:

- Windows-specific Spark/Hadoop configuration
- local Python worker setup for PySpark
- ensuring the pipeline runs reliably end to end

## Future Work

Future improvements can include:

- interactive dashboards
- cloud deployment
- orchestration with Airflow
- model-based recommendation features

## Conclusion

The project successfully demonstrates a scalable, modular, and portfolio-ready PySpark analytics pipeline that converts raw grocery transaction data into actionable insights.
