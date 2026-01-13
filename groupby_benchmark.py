# groupby_benchmark.py
import time
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, avg, sum as _sum, count

if __name__ == "__main__":
    spark = SparkSession.builder.appName("GroupByBenchmark").getOrCreate()
    num_rows = 200_000_000  # Adjust for workload intensity

    # Create DataFrame with many partitions and a grouping key
    df = spark.range(0, num_rows, numPartitions=256).withColumn(
        "mod_val", col("id") % 100
    )

    start_time = time.time()
    # Group by 'mod_val' and perform aggregations
    agg_df = df.groupBy("mod_val").agg(
        count("id").alias("count_id"),
        avg("id").alias("avg_id"),
        _sum("id").alias("sum_id"),
    )
    result = agg_df.collect()
    end_time = time.time()

    print("GroupBy benchmark result:", result)
    print("Total execution time: {:.2f} seconds".format(end_time - start_time))
    spark.stop()
