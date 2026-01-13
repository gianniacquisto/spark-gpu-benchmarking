# Spark GPU Benchmarking

This project contains benchmarking scripts for evaluating the performance of Spark with GPU acceleration. The benchmarks cover various operations such as filtering, grouping, joining, mapping, and sorting.

## Files

-   `benchmark_script.py`: Main script for running benchmarks.
-   `benchmark2.py`: Additional benchmark script.
-   `filter_benchmark.py`: Benchmark script for filtering operations.
-   `groupby_benchmark.py`: Benchmark script for grouping operations.
-   `join_benchmark.py`: Benchmark script for joining operations.
-   `map_benchmark.py`: Benchmark script for mapping operations.
-   `sort_benchmark.py`: Benchmark script for sorting operations.
-   `run.sh`: Shell script to run benchmarks.
-   `runBenchmarking.sh`: Shell script to run benchmarks.
-   `benchmark_results.txt`: Results of the benchmarking.
-   `timings.txt`: Timing information for benchmarks.
-   `cudf-25.02.0.jar`: cuDF library for GPU dataframes.
-   `rapids-4-spark_2.12-24.12.1.jar`: RAPIDS accelerator library for Spark.

## Usage

To run the benchmarks, use the following commands:

```sh
bash runBenchmarking.sh
```

## Results

The results of the benchmarks will be stored in `benchmark_results.txt` and `timings.txt`.

## Dependencies

-   Apache Spark
-   RAPIDS accelerator library for Spark: [Download rapids-4-spark_2.12-24.12.1.jar](https://repo1.maven.org/maven2/com/nvidia/rapids-4-spark_2.12/24.12.1/rapids-4-spark_2.12-24.12.1.jar)
-   cuDF library for GPU dataframes: [Download cudf-25.02.0.jar](https://repo1.maven.org/maven2/ai/rapids/cudf/25.02.0/cudf-25.02.0.jar)

## Setup

https://docs.nvidia.com/spark-rapids/user-guide/latest/getting-started/on-premise.html

I recommend running the following to setup nvidia drivers if using Ubuntu

```sh
sudo ubuntu-drivers autoinstall
sudo reboot
```

## License

This project is licensed under the MIT License.
