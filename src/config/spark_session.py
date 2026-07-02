import os
import sys
from pyspark.sql import SparkSession
from src.utils.constants import SPARK_APP_NAME, SPARK_LOCAL_DIR
from src.utils.helper_functions import ensure_directory_exists


def get_spark_session() -> SparkSession:
    """Initializes and returns a configured SparkSession."""
    ensure_directory_exists(SPARK_LOCAL_DIR)

    project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    java_home = os.environ.get("JAVA_HOME", os.path.join(project_root, "tmp", "jdk17", "jdk-17.0.19+10"))

    hadoop_home = os.environ.get("HADOOP_HOME")
    if not hadoop_home:
        fallback_hadoop_home = os.path.join("C:\\", "hadoop")
        if os.path.exists(fallback_hadoop_home):
            hadoop_home = fallback_hadoop_home
        else:
            hadoop_home = os.path.join(project_root, "tmp", "hadoop")

    if os.path.exists(hadoop_home):
        os.environ["HADOOP_HOME"] = hadoop_home
        os.environ["JAVA_HOME"] = java_home
        os.environ["PATH"] = os.path.join(hadoop_home, "bin") + os.pathsep + os.environ.get("PATH", "")
        os.environ["SPARK_LOCAL_IP"] = "127.0.0.1"

    python_executable = sys.executable
    os.environ["PYSPARK_PYTHON"] = python_executable
    os.environ["PYSPARK_DRIVER_PYTHON"] = python_executable

    # Configure Spark Session for optimal local performance
    spark = SparkSession.builder \
        .appName(SPARK_APP_NAME) \
        .config("spark.sql.shuffle.partitions", "4") \
        .config("spark.local.dir", SPARK_LOCAL_DIR) \
        .config("spark.driver.memory", "4g") \
        .config("spark.executor.memory", "4g") \
        .config("spark.pyspark.python", python_executable) \
        .config("spark.pyspark.driver.python", python_executable) \
        .config("spark.executorEnv.PYSPARK_PYTHON", python_executable) \
        .config("spark.executorEnv.PYSPARK_DRIVER_PYTHON", python_executable) \
        .config("spark.driver.bindAddress", "127.0.0.1") \
        .config("spark.driver.host", "127.0.0.1") \
        .getOrCreate()

    return spark
