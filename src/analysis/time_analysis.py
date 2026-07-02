from pyspark.sql import DataFrame
import pyspark.sql.functions as F
from src.utils.logger import logger
from src.utils.helper_functions import save_csv_output

def run_time_analysis(analytical_df: DataFrame) -> tuple:
    """Analyzes ordering behavior over hours of day and days of the week."""
    logger.info("Starting time-based order analysis...")
    
    # 1. Orders by hour of day
    orders_by_hour = analytical_df.groupBy("order_hour_of_day") \
        .agg(F.countDistinct("order_id").alias("order_count")) \
        .orderBy("order_hour_of_day")
        
    save_csv_output(orders_by_hour, "orders_by_hour.csv")
    
    # 2. Orders by day of week
    orders_by_day = analytical_df.groupBy("order_dow") \
        .agg(F.countDistinct("order_id").alias("order_count")) \
        .orderBy("order_dow")
        
    save_csv_output(orders_by_day, "orders_by_day.csv")
    logger.info("Saved time-based ordering trends.")
    
    return orders_by_hour, orders_by_day
