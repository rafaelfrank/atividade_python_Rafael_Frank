#pip install numpy
import numpy as np

def cria_matriz(linhas, colunas):
    return [[1 for _ in range(colunas)] for _ in range(linhas)]



# Teste com tempo de execução
n = 200   # coloque 10000 por sua conta e risco

A = cria_matriz(n, n)
B = cria_matriz(n, n)

A_numpy = np.array(A)
B_numpy = np.array(B)

print(type(A_numpy))
print(type(B_numpy))
