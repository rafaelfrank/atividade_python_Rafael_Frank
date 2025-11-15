import numpy as np
import time

def cria_matriz(linhas, colunas):
    return [[1 for _ in range(colunas)] for _ in range(linhas)]

n = 200

A = cria_matriz(n, n)
B = cria_matriz(n, n)

# convertendo para numpy
A_numpy = np.array(A)
B_numpy = np.array(B)

# medindo tempo
inicio = time.time()
C_numpy = np.matmul(A_numpy, B_numpy)
fim = time.time()

print(f"tempo usando numpy.matmul: {fim - inicio:.6f} segundos")
