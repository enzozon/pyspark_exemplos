from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count
import time



spark = SparkSession.builder \
    .appName("AnaliseENEM") \
    .getOrCreate()

df = spark.read.csv(
    "enem.csv",
    header=True,
    inferSchema=True
)

inicio = time.time()

resultado = (
    df.filter(col("nota_redacao") > 900)
      .groupBy("estado")
      .agg(count("*").alias("total"))
      .orderBy("total", ascending=False)
)

resultado.show(10)

fim = time.time()

print(f"Tempo: {fim-inicio:.2f} segundos")

spark.stop()