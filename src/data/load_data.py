import os
from pyspark.sql import SparkSession, DataFrame
from pyspark.sql.types import StructType, StructField, IntegerType, StringType, DoubleType
from src.utils.constants import RAW_DATA_PATH
from src.utils.logger import logger

# Explicit schemas for each dataset
SCHEMAS = {
    "aisles": StructType([
        StructField("aisle_id", IntegerType(), False),
        StructField("aisle", StringType(), False)
    ]),
    "departments": StructType([
        StructField("department_id", IntegerType(), False),
        StructField("department", StringType(), False)
    ]),
    "products": StructType([
        StructField("product_id", IntegerType(), False),
        StructField("product_name", StringType(), False),
        StructField("aisle_id", IntegerType(), False),
        StructField("department_id", IntegerType(), False)
    ]),
    "orders": StructType([
        StructField("order_id", IntegerType(), False),
        StructField("user_id", IntegerType(), False),
        StructField("eval_set", StringType(), False),
        StructField("order_number", IntegerType(), False),
        StructField("order_dow", IntegerType(), False),
        StructField("order_hour_of_day", IntegerType(), False),
        StructField("days_since_prior_order", DoubleType(), True)
    ]),
    "order_products_prior": StructType([
        StructField("order_id", IntegerType(), False),
        StructField("product_id", IntegerType(), False),
        StructField("add_to_cart_order", IntegerType(), False),
        StructField("reordered", IntegerType(), False)
    ]),
    "order_products_train": StructType([
        StructField("order_id", IntegerType(), False),
        StructField("product_id", IntegerType(), False),
        StructField("add_to_cart_order", IntegerType(), False),
        StructField("reordered", IntegerType(), False)
    ])
}

# Logical dataset name to actual filename mapping on disk
FILENAME_MAPPING = {
    "aisles": "aisles.csv",
    "departments": "departments.csv",
    "products": "products.csv",
    "orders": "orders.csv",
    "order_products_prior": "order_products__prior.csv",
    "order_products_train": "order_products__train.csv"
}

def load_dataset(spark: SparkSession, dataset_name: str) -> DataFrame:
    """Loads a raw CSV dataset using its logical name with an explicit schema and logical mapping."""
    if dataset_name not in FILENAME_MAPPING:
        raise ValueError(f"Unknown logical dataset name: {dataset_name}")
        
    filename = FILENAME_MAPPING[dataset_name]
    file_path = os.path.join(RAW_DATA_PATH, filename)
    schema = SCHEMAS[dataset_name]
    
    logger.info(f"Loading logical dataset '{dataset_name}' from actual path: {file_path}")
    
    df = spark.read \
        .format("csv") \
        .option("header", "true") \
        .schema(schema) \
        .load(file_path)
        
    return df
