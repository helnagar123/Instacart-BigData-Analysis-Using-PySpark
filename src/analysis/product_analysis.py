from pyspark.sql import DataFrame
from pyspark.sql.window import Window
import pyspark.sql.functions as F
from src.utils.logger import logger
from src.utils.constants import TOP_N_PRODUCTS
from src.utils.helper_functions import save_csv_output

def run_product_analysis(analytical_df: DataFrame) -> DataFrame:
    """Computes product-level analytics including overall top products and top products per department using Window functions."""
    logger.info("Starting product analysis...")
    
    # 1. Overall Top Products
    # Group by product and department details
    product_counts = analytical_df.groupBy("product_id", "product_name", "department") \
        .agg(F.count("order_id").alias("purchase_count"))
        
    # Use window function to rank products globally
    global_window = Window.orderBy(F.col("purchase_count").desc())
    ranked_products = product_counts.withColumn("rank", F.rank().over(global_window))
    
    top_products_overall = ranked_products.filter(F.col("rank") <= TOP_N_PRODUCTS)
    save_csv_output(top_products_overall, "top_products.csv")
    logger.info("Saved top products overall.")
    
    # 2. Top Products within each Department using window partition
    dept_window = Window.partitionBy("department").orderBy(F.col("purchase_count").desc())
    
    # Calculate row_number, rank, and dense_rank to demonstrate advanced window functions
    dept_ranked_products = product_counts \
        .withColumn("row_number", F.row_number().over(dept_window)) \
        .withColumn("rank", F.rank().over(dept_window)) \
        .withColumn("dense_rank", F.dense_rank().over(dept_window))
        
    # Save the top products per department (e.g. rank <= 5)
    top_products_by_dept = dept_ranked_products.filter(F.col("rank") <= 5)
    save_csv_output(top_products_by_dept, "top_products_by_department.csv")
    logger.info("Saved top products per department using window ranking functions.")
    
    return top_products_overall
