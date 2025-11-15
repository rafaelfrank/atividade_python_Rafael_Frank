#pip install pandas

import pandas as pd

# carrega o CSV
df = pd.read_csv("sitka_weather_2014.csv")

# define as colunas de datas e temperaturas
col_data = "AKST"
col_max = "Max TemperatureF"
col_min = "Min TemperatureF"

# extrai maxs e min
maximas = df[col_max]
minimas = df[col_min]

# descrição das colunas de temperatura
estatisticas = df[[col_max, col_min]].agg(["min", "max", "mean"])

# resultados
print(">>> Primeiras linhas do DataFrame:")
print(df.head(), "\n")

print(">>> Temperaturas máximas:")
print(maximas.head(), "\n")

print(">>> Temperaturas mínimas:")
print(minimas.head(), "\n")

print(">>> Estatísticas descritivas:")
print(estatisticas)