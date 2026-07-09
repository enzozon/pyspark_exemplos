from pyspark.sql import SparkSession
from pyspark.sql.functions import count
from pyspark.sql.functions import sum
import time

print("="*50)
print("APACHE SPARK")
print("="*50)

print("Inicializando Spark...")

# Cria a sessão principal do Spark
# Equivalente ao ponto de entrada da aplicação
spark = SparkSession.builder \
    .appName("StreamingAnalytics") \
    .getOrCreate()

print("Spark iniciado")

print("Lendo CSV distribuído...")

# Lê o arquivo CSV
# Spark divide automaticamente o arquivo
# em partições entre os workers
df = spark.read.csv(
    "streaming_logs.csv",
    header=True,
    inferSchema=True
)

print("Total de registros:")

# Conta o total de linhas
print(df.count())

# Inicia a contagem do tempo
inicio = time.time()

print("\nFilmes mais assistidos:")

# Agrupa os registros por filme
# Conta quantas visualizações existem
# Ordena do maior para o menor
resultado = (
    df.groupBy("filme")
      .agg(
          count("*").alias(
              "visualizacoes"
          )
      )
      .orderBy(
          "visualizacoes",
          ascending=False
      )
)

# Mostra os resultados
resultado.show()

print("\nTempo total assistido:")

# Soma o tempo assistido
# para cada filme
tempo = (
    df.groupBy("filme")
      .agg(
          sum(
              "minutos_assistidos"
          ).alias(
              "tempo_total"
          )
      )
      .orderBy(
          "tempo_total",
          ascending=False
      )
)

# Mostra o resultado
tempo.show()

# Finaliza a medição
fim = time.time()

print("\nTempo Spark:")
print(f"{fim-inicio:.2f} segundos")

print("\nEncerrando Spark...")

# Fecha a sessão Spark
spark.stop()

print("Processamento finalizado")