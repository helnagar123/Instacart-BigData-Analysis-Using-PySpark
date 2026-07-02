from pyspark.sql import DataFrame
import pyspark.sql.functions as F
from src.utils.logger import logger
from src.utils.helper_functions import save_csv_output

def run_basket_analysis(analytical_df: DataFrame) -> DataFrame:
    """Computes basket size analysis, generating frequency distributions for product counts per order."""
    logger.info("Starting basket size analysis...")
    
    # Calculate basket size per order
    order_baskets = analytical_df.groupBy("order_id") \
        .agg(F.count("product_id").alias("basket_size"))
        
    # Group by basket size to get distribution
    basket_distribution = order_baskets.groupBy("basket_size") \
        .agg(F.count("order_id").alias("order_count")) \
        .orderBy("basket_size")
        
    save_csv_output(basket_distribution, "basket_size.csv")
    logger.info("Saved basket size distribution.")
    
    return basket_distribution
