from faker import Faker
import pandas as pd
import random

fake = Faker("pt_BR")

dados = []

for i in range(10000000):
    dados.append({
        "id": i,
        "estado": random.choice(
            ["SP","RJ","ES","MG","BA","PR"]
        ),
        "idade": random.randint(16,60),
        "nota_matematica": random.randint(0,1000),
        "nota_redacao": random.randint(0,1000)
    })

df = pd.DataFrame(dados)

df.to_csv("enem.csv",index=False)