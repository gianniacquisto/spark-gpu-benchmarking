import time
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sin, cos, log, sqrt, avg, sum as _sum


def heavy_transformations(spark, num_rows):
    # Create a large DataFrame with a range from 0 to num_rows
    df = spark.range(0, num_rows).withColumn("value", (col("id") * 3) % 100)

    # Add several computational columns
    df = (
        df.withColumn("sin_val", sin(col("id") * 0.001))
        .withColumn("cos_val", cos(col("id") * 0.002))
        .withColumn("log_val", log(col("id") + 1))
        .withColumn("sqrt_val", sqrt(col("id") + 1))
    )

    # Perform a series of heavy transformations in a loop
    for i in range(10):
        # Create a new column based on modulus to create grouping keys
        df = df.withColumn(f"value_mod_{i}", col("value") % (i + 2))

        # Group by the new column and compute several aggregates
        agg_df = df.groupBy(f"value_mod_{i}").agg(
            avg("sin_val").alias(f"avg_sin_{i}"),  # Add suffix to prevent ambiguity
            _sum("cos_val").alias(f"sum_cos_{i}"),
            avg("log_val").alias(f"avg_log_{i}"),
            avg("sqrt_val").alias(f"avg_sqrt_{i}"),
        )

        # Join the aggregated results back to the original DataFrame
        df = df.join(agg_df, f"value_mod_{i}", how="left")

        # Filter rows to add additional computational overhead
        df = df.filter(col(f"avg_sin_{i}") > 0)  # No ambiguity now

    # Finally, sort the DataFrame to force a shuffle and further processing
    df = df.sort("id")

    return df


if __name__ == "__main__":
    spark = SparkSession.builder.appName("HeavyBenchmark").getOrCreate()

    num_rows = 5_000_000  # Adjust this number for desired workload intensity
    print(f"Starting heavy benchmark with {num_rows} rows.")

    start_time = time.time()
    df = heavy_transformations(spark, num_rows)

    # Force full computation
    result_count = df.count()
    end_time = time.time()

    print(f"Final row count: {result_count}")
    print(f"Total execution time: {end_time - start_time:.2f} seconds")

    spark.stop()
