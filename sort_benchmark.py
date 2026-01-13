# sort_benchmark.py
import time
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

if __name__ == "__main__":
    spark = SparkSession.builder.appName("SortBenchmark").getOrCreate()
    num_rows = 200_000_000  # Adjust as needed

    # Create a DataFrame
    df = spark.range(0, num_rows, numPartitions=256)

    start_time = time.time()
    # Sort the DataFrame by 'id' in descending order
    sorted_df = df.sort(col("id").desc())
    count_sorted = sorted_df.count()  # Force full computation
    end_time = time.time()

    print("Sort benchmark - row count:", count_sorted)
    print("Total execution time: {:.2f} seconds".format(end_time - start_time))
    spark.stop()
