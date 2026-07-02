from pyspark.sql import DataFrame
from pyspark.sql.functions import col, coalesce, lit
from src.utils.logger import logger

def clean_orders(df: DataFrame) -> DataFrame:
    """Cleans orders DataFrame: fills missing values and drops duplicates."""
    logger.info("Cleaning orders DataFrame...")
    # First orders for a user have null days_since_prior_order. We can impute them with 0.0.
    cleaned_df = df.withColumn(
        "days_since_prior_order", 
        coalesce(col("days_since_prior_order"), lit(0.0))
    ).dropDuplicates(["order_id"])
    
    cleaned_df.cache()
    logger.info("Cleaned and cached orders DataFrame.")
    return cleaned_df

def clean_generic(df: DataFrame, df_name: str, unique_keys: list) -> DataFrame:
    """Cleans a generic DataFrame by removing duplicate records based on unique keys and caching it."""
    logger.info(f"Cleaning {df_name} DataFrame...")
    cleaned_df = df.dropDuplicates(unique_keys)
    cleaned_df.cache()
    logger.info(f"Cleaned and cached {df_name} DataFrame.")
    return cleaned_df
