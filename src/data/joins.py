from pyspark.sql import DataFrame
from src.utils.logger import logger
from src.utils.helper_functions import save_parquet_dataset

def join_datasets(
    orders_df: DataFrame,
    order_products_prior_df: DataFrame,
    order_products_train_df: DataFrame,
    products_df: DataFrame,
    departments_df: DataFrame,
    aisles_df: DataFrame
) -> DataFrame:
    """Unions order products and joins with orders, products, departments, and aisles to build the final analytical dataset."""
    logger.info("Unioning order_products_prior and order_products_train...")
    
    # Standard union of the two transaction DataFrames
    order_products_df = order_products_prior_df.union(order_products_train_df)
    
    logger.info("Performing joins to create the final analytical DataFrame...")
    # Join sequence: order_products -> orders -> products -> departments -> aisles
    analytical_df = order_products_df \
        .join(orders_df, on="order_id", how="inner") \
        .join(products_df, on="product_id", how="inner") \
        .join(departments_df, on="department_id", how="inner") \
        .join(aisles_df, on="aisle_id", how="inner")
        
    logger.info("Persisting analytical DataFrame...")
    analytical_df.persist()
    
    # Save as Parquet
    save_parquet_dataset(analytical_df, "analytical_dataset")
    
    return analytical_df
