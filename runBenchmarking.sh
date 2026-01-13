#!/bin/bash
# run_all_benchmarks.sh

# Set the path to your Spark submit command
SPARK_SUBMIT="/opt/spark/bin/spark-submit"

# Path to your RAPIDS jar (ensure this is the correct version and location)
RAPIDS_JAR="rapids-4-spark_2.12-24.12.1.jar"

CPU_CONF="--conf spark.sql.shuffle.partitions=512"

# GPU-related configurations
GPU_CONF="--conf spark.plugins=com.nvidia.spark.SQLPlugin --conf spark.sql.shuffle.partitions=512 --conf spark.rapids.sql.batchSizeBytes=512m --conf spark.rapids.sql.concurrentGpuTasks=4 --conf spark.rapids.sql.explain=NOT_ON_GPU"

# List of benchmark scripts (adjust filenames/paths as necessary)
# BENCHMARKS=(groupby_benchmark.py join_benchmark.py filter_benchmark.py map_benchmark.py sort_benchmark.py)
BENCHMARKS=(groupby_benchmark.py sort_benchmark.py map_benchmark.py)

# File to store benchmark outputs and summary
LOGFILE="benchmark_results.txt"

# Clear the logfile at the start
echo "Benchmark Results - $(date)" > "$LOGFILE"
echo "===================================" >> "$LOGFILE"

# Associative arrays to store execution times
declare -A cpu_times
declare -A gpu_times

echo "===== Running CPU Benchmarks (no RAPIDS) =====" | tee -a "$LOGFILE"
for script in "${BENCHMARKS[@]}"; do
    echo ">> Running ${script} (CPU only)" | tee -a "$LOGFILE"
    # Capture the output of the benchmark run
    output=$($SPARK_SUBMIT $CPU_CONF $script)
    echo "$output" | tee -a "$LOGFILE"
    # Parse the line containing "Total execution time:" and extract the numeric value
    exec_time=$(echo "$output" | grep "Total execution time:" | awk '{print $4}')
    cpu_times["$script"]=$exec_time
    echo "---------------------------------------------------" | tee -a "$LOGFILE"
done

echo "" | tee -a "$LOGFILE"
echo "===== Running GPU Benchmarks (with RAPIDS) =====" | tee -a "$LOGFILE"
for script in "${BENCHMARKS[@]}"; do
    echo ">> Running ${script} (GPU mode)" | tee -a "$LOGFILE"
    output=$($SPARK_SUBMIT --jars $RAPIDS_JAR $GPU_CONF $script)
    echo "$output" | tee -a "$LOGFILE"
    exec_time=$(echo "$output" | grep "Total execution time:" | awk '{print $4}')
    gpu_times["$script"]=$exec_time
    echo "---------------------------------------------------" | tee -a "$LOGFILE"
done

echo "" | tee -a "$LOGFILE"
echo "===== Benchmark Summary =====" | tee -a "$LOGFILE"
printf "%-25s %-15s %-15s\n" "Benchmark Script" "CPU Time (s)" "GPU Time (s)" | tee -a "$LOGFILE"
for script in "${BENCHMARKS[@]}"; do
    printf "%-25s %-15s %-15s\n" "$script" "${cpu_times[$script]}" "${gpu_times[$script]}" | tee -a "$LOGFILE"
done

echo "All benchmarks completed. Detailed results can be found in ${LOGFILE}"
