import time

def multiplica_matrizes(A, B):
    linhas_A = len(A)
    colunas_A = len(A[0])
    colunas_B = len(B[0])

    resultado = [[0 for _ in range(colunas_B)] for _ in range(linhas_A)]

    for i in range(linhas_A):
        for j in range(colunas_B):
            soma = 0
            for k in range(colunas_A):
                soma += A[i][k] * B[k][j]
            resultado[i][j] = soma

    return resultado

def cria_matriz(linhas, colunas):
    return [[1 for _ in range(colunas)] for _ in range(linhas)]



# Teste com tempo de execução
n = 200   # coloque 10000 por sua conta e risco

A = cria_matriz(n, n)
B = cria_matriz(n, n)

inicio = time.time()
C = multiplica_matrizes(A, B)
fim = time.time()

print(f"Tempo de execução: {fim - inicio:.4f} segundos")
