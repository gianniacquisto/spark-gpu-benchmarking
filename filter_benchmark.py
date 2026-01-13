# filter_benchmark.py
import time
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

if __name__ == "__main__":
    spark = SparkSession.builder.appName("FilterBenchmark").getOrCreate()
    num_rows = 200_000_000  # Adjust as needed

    # Create DataFrame with a column to filter on
    df = spark.range(0, num_rows, numPartitions=256).withColumn(
        "value", col("id") % 1000
    )

    start_time = time.time()
    # Apply a heavy filter condition
    filtered_df = df.filter((col("value") > 100) & (col("value") < 900))
    count_filtered = filtered_df.count()  # Force computation
    end_time = time.time()

    print("Filter benchmark - filtered row count:", count_filtered)
    print("Total execution time: {:.2f} seconds".format(end_time - start_time))
    spark.stop()
