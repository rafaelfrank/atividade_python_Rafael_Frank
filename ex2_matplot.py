#pip install matplotlib

import pandas as pd
import matplotlib.pyplot as plt

#le o arquivo
df = pd.read_csv("sitka_weather_2014.csv")

#seleciona as colunas
col_data = "AKST"
col_max = "Max TemperatureF"
col_min = "Min TemperatureF"

datas = df[col_data]
temp_max = df[col_max]
temp_min = df[col_min]

#criação do gráfico
plt.figure(figsize=(12, 6))

plt.plot(datas, temp_max, label="Temperatura Máxima")
plt.plot(datas, temp_min, label="Temperatura Mínima")

#Títulos e e nomeação dos eixos
plt.title("Temperaturas Máximas e Mínimas - Sitka, 2014")
plt.xlabel("Data")
plt.ylabel("Temperatura (F)")

plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

# mostra o grafico
plt.show()
