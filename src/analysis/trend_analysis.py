from pyspark.sql import DataFrame
from pyspark.sql.window import Window
import pyspark.sql.functions as F
from src.utils.logger import logger
from src.utils.helper_functions import save_csv_output

def run_trend_analysis(analytical_df: DataFrame) -> DataFrame:
    """Performs hour-over-hour ordering trend analysis using lag() and lead() window functions."""
    logger.info("Starting trend analysis with PySpark Window lag/lead functions...")
    
    # Aggregate order counts per hour of day
    hour_counts = analytical_df.groupBy("order_hour_of_day") \
        .agg(F.countDistinct("order_id").alias("order_count"))
        
    # We order by order_hour_of_day from 0 to 23
    trend_window = Window.orderBy("order_hour_of_day")
    
    # Calculate previous hour order count and next hour order count
    trends_df = hour_counts \
        .withColumn("prev_hour_orders", F.lag("order_count", 1).over(trend_window)) \
        .withColumn("next_hour_orders", F.lead("order_count", 1).over(trend_window))
        
    # Compute hour-over-hour differences
    trends_df = trends_df.withColumn(
        "hoh_difference", 
        F.col("order_count") - F.col("prev_hour_orders")
    ).withColumn(
        "hoh_growth_rate",
        F.round((F.col("hoh_difference") / F.col("prev_hour_orders")) * 100, 2)
    ).orderBy("order_hour_of_day")
    
    save_csv_output(trends_df, "hourly_trends.csv")
    logger.info("Saved hourly order trend analysis.")
    
    return trends_df
