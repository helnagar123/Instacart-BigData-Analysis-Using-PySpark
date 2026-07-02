import os
from typing import Dict, Any
from pyspark.sql import DataFrame, SparkSession
import pyspark.sql.functions as F
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from src.utils.logger import logger
from src.utils.helper_functions import save_csv_output, save_figure

def run_kpi_analysis(analytical_df: DataFrame, spark: SparkSession = None) -> Dict[str, Any]:
    """Generates global project KPIs and saves a KPI summary visualization."""
    logger.info("Computing global KPIs...")
    
    # 1. Total Orders
    total_orders = analytical_df.select("order_id").distinct().count()
    
    # 2. Total Customers
    total_customers = analytical_df.select("user_id").distinct().count()
    
    # 3. Total Products (purchased products)
    total_products = analytical_df.select("product_id").distinct().count()
    
    # 4. Total Departments (departments involved)
    total_departments = analytical_df.select("department_id").distinct().count()
    
    # 5. Average Basket Size
    # Group by order_id, count products, then average
    basket_sizes = analytical_df.groupBy("order_id").count()
    avg_basket_size = basket_sizes.select(F.avg("count")).collect()[0][0]
    
    kpis = {
        "Total Orders": total_orders,
        "Total Customers": total_customers,
        "Total Products": total_products,
        "Total Departments": total_departments,
        "Average Basket Size": round(avg_basket_size, 2)
    }
    
    logger.info(f"Computed KPIs: {kpis}")
    
    # Save KPIs to CSV
    kpi_df = pd.DataFrame(list(kpis.items()), columns=["KPI", "Value"])
    # Convert back to Spark DF to save using helper functions or save directly
    if spark:
        spark_kpi_df = spark.createDataFrame(kpi_df)
        save_csv_output(spark_kpi_df, "kpis.csv")
    
    # Plot KPI summary visualization
    generate_kpi_summary_visualization(kpis)
    
    return kpis

def generate_kpi_summary_visualization(kpis: Dict[str, Any]) -> None:
    """Generates a professional KPI summary visual block and saves it to disk."""
    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(1, 5, figsize=(18, 4))
    fig.suptitle("Instacart Big Data Analytics - Key Performance Indicators (KPIs)", fontsize=16, fontweight="bold", y=1.08)
    
    colors = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd"]
    
    for i, (kpi_name, val) in enumerate(kpis.items()):
        ax = axes[i]
        ax.set_facecolor("#f9f9f9")
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['left'].set_visible(False)
        ax.spines['bottom'].set_visible(False)
        ax.get_xaxis().set_visible(False)
        ax.get_yaxis().set_visible(False)
        
        # Draw colored header block
        ax.axhspan(0.7, 1.0, facecolor=colors[i], alpha=0.9)
        
        # Text alignment
        ax.text(0.5, 0.85, kpi_name.upper(), fontsize=10, color="white", fontweight="bold", ha="center", va="center")
        
        # Display value formatted nicely
        if val >= 1_000_000:
            formatted_val = f"{val/1_000_000:.2f}M"
        elif val >= 1_000:
            formatted_val = f"{val/1_000:.1f}K"
        else:
            formatted_val = str(val)
            
        ax.text(0.5, 0.35, formatted_val, fontsize=24, color="#333333", fontweight="bold", ha="center", va="center")
        
    plt.tight_layout()
    save_figure(fig, "kpi_summary.png")
