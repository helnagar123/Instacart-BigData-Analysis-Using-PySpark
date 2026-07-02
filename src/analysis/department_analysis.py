from pyspark.sql import DataFrame
import pyspark.sql.functions as F
from src.utils.logger import logger
from src.utils.helper_functions import save_csv_output

def run_department_analysis(analytical_df: DataFrame) -> DataFrame:
    """Computes department-level analytics including contribution percentages and rank."""
    logger.info("Starting department analysis...")
    
    total_purchases = analytical_df.count()
    
    dept_counts = analytical_df.groupBy("department_id", "department") \
        .agg(F.count("order_id").alias("purchase_count"))
        
    # Calculate percentage contribution
    dept_analysis = dept_counts.withColumn(
        "percentage_contribution", 
        F.round((F.col("purchase_count") / total_purchases) * 100, 2)
    ).orderBy(F.col("purchase_count").desc())
    
    save_csv_output(dept_analysis, "top_departments.csv")
    logger.info("Saved top departments list.")
    
    return dept_analysis
