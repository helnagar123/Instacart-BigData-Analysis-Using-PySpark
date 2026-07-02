# 🚀 Instacart Big Data Analysis with PySpark

![Python](https://img.shields.io/badge/Python-3.13-blue)
![PySpark](https://img.shields.io/badge/PySpark-4.1.2-orange)
![Spark](https://img.shields.io/badge/Apache%20Spark-4.1.2-ff69b4)
![Pandas](https://img.shields.io/badge/Pandas-2.3.2-150458)
![License](https://img.shields.io/badge/License-MIT-green)

## Overview

This repository showcases a professional end-to-end big data analytics pipeline for the Instacart Market Basket Analysis dataset. Built with Python and Apache Spark, it transforms raw transactional data into a curated analytical dataset, computes business KPIs, and generates insightful visual reports for product, department, customer, and time-based behavior analysis.

## Why This Project Matters

- Demonstrates real-world data engineering and analytics workflows
- Uses distributed processing with PySpark for large-scale datasets
- Implements production-style modular architecture
- Produces both tabular and visual outputs suitable for portfolio presentation

## Key Features

- Explicit Spark schemas for reliable ingestion
- Modular pipeline design for maintainability
- Data cleaning and deduplication workflows
- Advanced analytics using Spark window functions
- Parquet-based storage for optimized downstream use
- Automated reports and charts for executive review

## Architecture Diagram

```text
Raw CSV Data
   ↓
Data Ingestion / Schema Validation
   ↓
Data Cleaning & Standardization
   ↓
Join & Enrichment Layer
   ↓
Analytics Modules
   ↓
CSV + Parquet + Figure Outputs
```

## Project Structure

```text
├── data/
│   ├── raw/
│   └── processed/
├── docs/
│   ├── findings.md
│   └── project_report.md
├── notebooks/
├── outputs/
│   ├── figures/
│   └── tables/
├── src/
│   ├── analysis/
│   ├── config/
│   ├── data/
│   ├── utils/
│   └── visualization/
├── pipeline.py
├── requirements.txt
└── README.md
```

## Dataset Information

The project uses the Instacart Market Basket Analysis dataset, containing:

- orders
- products
- departments
- aisles
- order products prior/train history

## Technologies Used

- Python 3.13
- PySpark 4.1.2
- Pandas
- Matplotlib
- Seaborn
- Java 17 (for Spark runtime)

## Installation

```bash
pip install -r requirements.txt
```

## How to Run

```bash
python pipeline.py
```

## Pipeline Workflow

1. Load raw CSV datasets with explicit schemas
2. Clean and validate data
3. Join transaction, order, product, and department data
4. Persist the analytical dataset as Parquet
5. Compute KPIs and analytical metrics
6. Generate charts and reports

## Output Examples

The pipeline generates:

- KPI summaries in CSV format
- Top-product and top-department rankings
- Customer activity summaries
- Basket-size distributions
- Hourly and daily ordering trends
- Executive and technical Markdown reports

## Generated Reports

- [docs/findings.md](docs/findings.md)
- [docs/project_report.md](docs/project_report.md)

## Project Highlights

- Processed over 3.3 million orders
- Identified top products such as bananas and organic strawberries
- Revealed strong purchasing concentration around produce and dairy departments
- Demonstrated advanced Spark window functions for ranking and trend analysis

## Future Improvements

- Add a dashboard interface
- Introduce automated scheduling and orchestration
- Expand analysis to customer segmentation and recommender logic
- Add unit tests and CI/CD integration

## License

This project is licensed under the MIT License.

## Author

Hassan elnagar
