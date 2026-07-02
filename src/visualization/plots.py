import matplotlib.pyplot as plt
import seaborn as sns
from pyspark.sql import DataFrame
from src.utils.helper_functions import save_figure
from src.utils.logger import logger

def generate_all_plots(
    top_products_df: DataFrame,
    top_departments_df: DataFrame,
    orders_by_hour_df: DataFrame,
    orders_by_day_df: DataFrame,
    basket_distribution_df: DataFrame
) -> None:
    """Generates and saves all project analytical visualizations."""
    logger.info("Generating and rendering plots...")
    sns.set_theme(style="whitegrid")
    
    # 1. Top Products Plot
    logger.info("Plotting top products...")
    top_products_pd = top_products_df.toPandas()
    fig1, ax1 = plt.subplots(figsize=(10, 6))
    sns.barplot(
        data=top_products_pd, 
        y="product_name", 
        x="purchase_count", 
        hue="department", 
        palette="viridis",
        ax=ax1,
        legend=True
    )
    ax1.set_title("Top 10 Selling Products Overall", fontsize=14, fontweight="bold", pad=15)
    ax1.set_xlabel("Purchase Volume", fontsize=12)
    ax1.set_ylabel("Product Name", fontsize=12)
    save_figure(fig1, "top_products.png")
    
    # 2. Top Departments Plot
    logger.info("Plotting top departments...")
    top_departments_pd = top_departments_df.toPandas()
    fig2, ax2 = plt.subplots(figsize=(10, 6))
    sns.barplot(
        data=top_departments_pd.head(10), 
        x="purchase_count", 
        y="department", 
        palette="magma",
        ax=ax2
    )
    ax2.set_title("Top Departments by Purchase Volume", fontsize=14, fontweight="bold", pad=15)
    ax2.set_xlabel("Purchase Volume", fontsize=12)
    ax2.set_ylabel("Department", fontsize=12)
    save_figure(fig2, "top_departments.png")
    
    # 3. Orders by Hour
    logger.info("Plotting orders by hour...")
    orders_by_hour_pd = orders_by_hour_df.toPandas()
    fig3, ax3 = plt.subplots(figsize=(10, 5))
    sns.lineplot(
        data=orders_by_hour_pd, 
        x="order_hour_of_day", 
        y="order_count", 
        marker="o", 
        color="#2b8cbe",
        linewidth=2.5,
        ax=ax3
    )
    ax3.set_title("Distribution of Orders by Hour of Day", fontsize=14, fontweight="bold", pad=15)
    ax3.set_xlabel("Hour of Day (0-23)", fontsize=12)
    ax3.set_ylabel("Order Count", fontsize=12)
    ax3.set_xticks(range(0, 24))
    save_figure(fig3, "orders_by_hour.png")
    
    # 4. Orders by Day of Week
    logger.info("Plotting orders by day of week...")
    orders_by_day_pd = orders_by_day_df.toPandas()
    # Map 0-6 to Day names. Standard Instacart day 0 is Sunday, 1 is Monday, etc.
    day_map = {0: "Sunday", 1: "Monday", 2: "Tuesday", 3: "Wednesday", 4: "Thursday", 5: "Friday", 6: "Saturday"}
    orders_by_day_pd["day_name"] = orders_by_day_pd["order_dow"].map(day_map)
    
    fig4, ax4 = plt.subplots(figsize=(10, 5))
    sns.barplot(
        data=orders_by_day_pd, 
        x="day_name", 
        y="order_count", 
        palette="coolwarm",
        ax=ax4
    )
    ax4.set_title("Distribution of Orders by Day of Week", fontsize=14, fontweight="bold", pad=15)
    ax4.set_xlabel("Day of Week", fontsize=12)
    ax4.set_ylabel("Order Count", fontsize=12)
    save_figure(fig4, "orders_by_day.png")
    
    # 5. Basket Size Distribution
    logger.info("Plotting basket size distribution...")
    basket_distribution_pd = basket_distribution_df.toPandas()
    fig5, ax5 = plt.subplots(figsize=(10, 5))
    # Clip basket sizes to 30 for clear visualization of the main distribution
    clipped_distribution = basket_distribution_pd[basket_distribution_pd["basket_size"] <= 30]
    sns.barplot(
        data=clipped_distribution, 
        x="basket_size", 
        y="order_count", 
        color="#78c679",
        ax=ax5
    )
    ax5.set_title("Distribution of Basket Sizes (Items per Order)", fontsize=14, fontweight="bold", pad=15)
    ax5.set_xlabel("Basket Size (Clipped at 30)", fontsize=12)
    ax5.set_ylabel("Order Count", fontsize=12)
    # Set tick labels every 2 items
    ax5.set_xticks(range(0, 30, 2))
    save_figure(fig5, "basket_distribution.png")
    
    logger.info("All analytical plots generated successfully.")
