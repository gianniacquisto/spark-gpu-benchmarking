# map_benchmark_project.py
import time
import functools
import operator
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, lit, sqrt

if __name__ == "__main__":
    spark = SparkSession.builder.appName("MapBenchmarkProject").getOrCreate()
    
    # Adjust the number of rows and partitions for your cluster and memory limits
    num_rows = 1_000_000_000  # 1 billion rows
    # Increase the number of partitions to help spread out the work
    df = spark.range(0, num_rows, numPartitions=1024)
    
    # Construct an expression for heavy computation:
    # heavy_result = sqrt(id+0) + sqrt(id+1) + ... + sqrt(id+99)
    heavy_expr = functools.reduce(operator.add, [sqrt(col("id") + lit(i)) for i in range(100)])
    
    start_time = time.time()
    
    # Create a new DataFrame with the computed column
    result_df = df.select(col("id"), heavy_expr.alias("heavy_result"))
    
    # To force computation, aggregate the heavy_result column (e.g., compute the sum across all rows)
    total = result_df.agg({"heavy_result": "sum"}).collect()
    
    end_time = time.time()
    
    print("Map benchmark (project version) - aggregated heavy result:", total)
    print("Total execution time: {:.2f} seconds".format(end_time - start_time))
    
    spark.stop()
