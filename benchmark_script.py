import time
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, avg


def benchmark_query(spark, label):
    # Create a DataFrame with 10 million rows
    df = spark.range(0, 100000000).withColumn("value", (col("id") * 3) % 100)

    # Perform an aggregation: group by "value" and compute the average of "id"
    agg_df = df.groupBy("value").agg(avg("id").alias("avg_id"))

    # Trigger the computation and measure the time
    start_time = time.time()
    count = agg_df.count()  # using count() to force computation
    end_time = time.time()

    print(
        f"{label} - Row Count: {count}, Execution Time: {end_time - start_time:.2f} seconds"
    )


if __name__ == "__main__":
    # Build the Spark session
    spark = SparkSession.builder.appName("RAPIDS Benchmark").getOrCreate()

    benchmark_query(spark, "Benchmark Run")

    spark.stop()
