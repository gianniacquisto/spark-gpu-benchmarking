# join_benchmark.py
import time
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

if __name__ == "__main__":
    spark = SparkSession.builder.appName("JoinBenchmark").getOrCreate()
    num_rows = 50_000_000  # Adjust as needed

    # Create two DataFrames with a common key for joining
    df1 = (
        spark.range(0, num_rows).withColumn("key", col("id") % 1000).repartition("key")
    )
    df2 = (
        spark.range(0, num_rows)
        .withColumn("key", col("id") % 1000)
        .withColumn("value", col("id") * 2)
    ).repartition("key")

    start_time = time.time()
    joined_df = df1.join(df2, on="key", how="inner")
    count_join = joined_df.count()  # Force full computation
    end_time = time.time()

    print("Join benchmark - joined row count:", count_join)
    print("Total execution time: {:.2f} seconds".format(end_time - start_time))
    spark.stop()
