import random

def cria_matriz(linhas, colunas):
    return [[random.random() for _ in range(colunas)] for _ in range(linhas)]

def multiplica_matrizes(A, B):
    linhas_A = len(A)
    colunas_A = len(A[0])
    colunas_B = len(B[0])

    # Cria matriz resultado
    resultado = [[0 for _ in range(colunas_B)] for _ in range(linhas_A)]

    # Multiplicação
    for i in range(linhas_A):
        for j in range(colunas_B):
            soma = 0
            for k in range(colunas_A):
                soma += A[i][k] * B[k][j]
            resultado[i][j] = soma

    return resultado


#matriz 10 mil
n = 10000

A = cria_matriz(n, n)
B = cria_matriz(n, n)

#boa sorte.. 
C = multiplica_matrizes(A, B)
