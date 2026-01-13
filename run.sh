# i think this is not really useful but can be used as an example

/opt/spark/bin/spark-submit \
  --jars rapids-4-spark_2.12-24.12.1.jar \
  --conf spark.plugins=com.nvidia.spark.SQLPlugin \
  --conf spark.executor.resource.gpu.amount=1 \
  --conf spark.task.resource.gpu.amount=0.05 \
  --conf spark.rapids.sql.incompatibleOps.enabled=true \
  groupBy.py

/opt/spark/bin/spark-submit \
    --jars rapids-4-spark_2.12-24.12.1.jar \
    --conf spark.plugins=com.nvidia.spark.SQLPlugin \
    --conf spark.rapids.sql.concurrentGpuTasks=20 \
    --conf spark.rapids.memory.gpu.maxAllocFraction=0.9 \
    --conf spark.sql.shuffle.partitions=200 \
    --conf spark.default.parallelism=200 \
    benchmark2.py

/opt/spark/bin/spark-submit \
    --jars rapids-4-spark_2.12-24.12.1.jar \
    --conf spark.plugins=com.nvidia.spark.SQLPlugin \
    --conf spark.rapids.sql.concurrentGpuTasks=2 \
    --conf spark.sql.shuffle.partitions=512 \
    --conf spark.default.parallelism=256 \
    benchmark2.py

/opt/spark/bin/spark-submit \
    benchmark2.py

/opt/spark/bin/spark-submit \
    --conf spark.sql.shuffle.partitions=200 \
    --conf spark.default.parallelism=200 \
    benchmark2.py

/opt/spark/bin/spark-shell --jars rapids-4-spark_2.12-24.12.1.jar \
--conf spark.plugins=com.nvidia.spark.SQLPlugin \
--conf spark.rapids.sql.concurrentGpuTasks=20



/opt/spark/bin/spark-submit \
  --jars rapids-4-spark_2.12-24.12.1.jar \
    --conf spark.rapids.sql.concurrentGpuTasks=20 \
  groupBy.py

  /opt/spark/bin/spark-submit \
    benchmark2.py