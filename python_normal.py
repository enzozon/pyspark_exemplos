import pandas as pd
import time

print("="*50)
print("PYTHON TRADICIONAL")
print("="*50)

# Inicia a medição do tempo
inicio = time.time()

print("Lendo CSV...")

# Carrega todo o arquivo CSV para a memória RAM
df = pd.read_csv("streaming_logs.csv")

print("Total de registros:")
print(len(df))

print("\nFilmes mais assistidos:")

# Agrupa registros por filme
# Conta quantas vezes cada filme aparece
# Ordena do maior para o menor
resultado = (
    df.groupby("filme")
      .size()
      .sort_values(ascending=False)
)

# Mostra os 5 primeiros resultados
print(resultado.head(5))

print("\nTempo total assistido por filme:")

# Soma todos os minutos assistidos
# Agrupando por filme
tempo = (
    df.groupby("filme")
      ["minutos_assistidos"]
      .sum()
      .sort_values(ascending=False)
)

print(tempo.head(5))

# Finaliza a medição do tempo
fim = time.time()

print("\nTempo Python:")
print(f"{fim-inicio:.2f} segundos")

print("\nProcessamento finalizado")