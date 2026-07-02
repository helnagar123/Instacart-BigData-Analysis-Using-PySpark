from pyspark.sql import DataFrame
from pyspark.sql.window import Window
import pyspark.sql.functions as F
from src.utils.logger import logger
from src.utils.constants import TOP_N_CUSTOMERS
from src.utils.helper_functions import save_csv_output

def run_customer_analysis(analytical_df: DataFrame) -> DataFrame:
    """Computes customer behavioral insights and ranks the most active customers using PySpark Window functions."""
    logger.info("Starting customer analysis...")
    
    # Customer order counts and unique product counts
    customer_stats = analytical_df.groupBy("user_id") \
        .agg(
            F.countDistinct("order_id").alias("total_orders"),
            F.count("product_id").alias("total_products_ordered"),
            F.avg("add_to_cart_order").alias("average_basket_position")
        )
        
    # Rank customers using Window function based on total orders
    customer_window = Window.orderBy(F.col("total_orders").desc(), F.col("total_products_ordered").desc())
    ranked_customers = customer_stats \
        .withColumn("customer_rank", F.dense_rank().over(customer_window))
        
    top_customers = ranked_customers.filter(F.col("customer_rank") <= TOP_N_CUSTOMERS)
    
    save_csv_output(top_customers, "top_customers.csv")
    logger.info("Saved top customers analysis.")
    
    return top_customers
