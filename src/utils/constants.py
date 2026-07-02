import os

# Project Root Directory
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Filesystem Paths
RAW_DATA_PATH = os.path.join(PROJECT_ROOT, "data", "raw")
PROCESSED_DATA_PATH = os.path.join(PROJECT_ROOT, "data", "processed")
OUTPUT_TABLES_PATH = os.path.join(PROJECT_ROOT, "outputs", "tables")
OUTPUT_FIGURES_PATH = os.path.join(PROJECT_ROOT, "outputs", "figures")
REPORTS_PATH = os.path.join(PROJECT_ROOT, "reports")

# Analysis Parameters
TOP_N_PRODUCTS = 10
TOP_N_CUSTOMERS = 10
TOP_N_DEPARTMENTS = 10

# Spark Configuration Constants
SPARK_APP_NAME = "InstacartBigDataAnalysis"
SPARK_LOCAL_DIR = os.path.join(PROJECT_ROOT, "tmp", "spark-temp")
