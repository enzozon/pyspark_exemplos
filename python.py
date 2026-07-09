import pandas as pd
import time

inicio = time.time()

df = pd.read_csv("enem.csv")

resultado = (
    df[df["nota_redacao"] > 900]
    .groupby("estado")
    .size()
    .sort_values(ascending=False)
)

print(resultado.head(10))

fim = time.time()

print(f"Tempo: {fim-inicio:.2f} segundos")