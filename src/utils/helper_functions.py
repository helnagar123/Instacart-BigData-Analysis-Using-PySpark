import os
import matplotlib.pyplot as plt
from pyspark.sql import DataFrame
from src.utils.logger import logger
from src.utils.constants import OUTPUT_TABLES_PATH, OUTPUT_FIGURES_PATH, PROCESSED_DATA_PATH

def ensure_directory_exists(directory_path: str) -> None:
    """Creates a directory if it does not exist."""
    if not os.path.exists(directory_path):
        os.makedirs(directory_path, exist_ok=True)
        logger.info(f"Created directory: {directory_path}")

def save_csv_output(df: DataFrame, filename: str) -> None:
    """Converts a Spark DataFrame to a Pandas DataFrame and saves it as CSV."""
    ensure_directory_exists(OUTPUT_TABLES_PATH)
    target_path = os.path.join(OUTPUT_TABLES_PATH, filename)
    # Convert to Pandas and save
    pandas_df = df.toPandas()
    pandas_df.to_csv(target_path, index=False)
    logger.info(f"Saved CSV table to {target_path} (rows: {len(pandas_df)})")

def save_figure(fig: plt.Figure, filename: str) -> None:
    """Saves a matplotlib figure to the figures directory."""
    ensure_directory_exists(OUTPUT_FIGURES_PATH)
    target_path = os.path.join(OUTPUT_FIGURES_PATH, filename)
    fig.savefig(target_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    logger.info(f"Saved figure to {target_path}")

def save_parquet_dataset(df: DataFrame, directory_name: str) -> None:
    """Saves a Spark DataFrame in Parquet format to the processed data directory."""
    ensure_directory_exists(PROCESSED_DATA_PATH)
    target_path = os.path.join(PROCESSED_DATA_PATH, directory_name)
    logger.info(f"Saving Parquet dataset to {target_path}...")
    df.write.mode("overwrite").parquet(target_path)
    logger.info(f"Saved Parquet dataset successfully.")
