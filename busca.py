import numpy as np
# Definindo a matriz A e o vetor x com valores concretos
A = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]])
x = np.array([1, 0, -1])

n_linhas, n_colunas = A.shape

# ---------------------------------------------------------
# Abordagem 1: por linhas (dot product linha a linha)
# B[i] é completado inteiramente antes de passar para o próximo i
# ---------------------------------------------------------
B_linhas = np.zeros(n_linhas)
for i in range(n_linhas):          # para cada linha i
    for j in range(n_colunas):     # percorre as colunas
        B_linhas[i] = B_linhas[i] + A[i, j] * x[j]

# ---------------------------------------------------------
# Abordagem 2: por colunas (combinação linear das colunas de A)
# a cada passo, TODO o vetor B é atualizado de uma vez
# ---------------------------------------------------------
B_colunas = np.zeros(n_linhas)
for j in range(n_colunas):         # para cada coluna j
    for i in range(n_linhas):      # percorre as linhas
        B_colunas[i] = B_colunas[i] + A[i, j] * x[j]

# ---------------------------------------------------------
# Versão vetorizada da abordagem por colunas (mais próxima do que o NumPy faz internamente)
# ---------------------------------------------------------
B_vetorizado = np.zeros(n_linhas)
for j in range(n_colunas):
    B_vetorizado += A[:, j] * x[j]   # atualiza o vetor inteiro de uma vez

# ---------------------------------------------------------
# Resultado de referência do NumPy
# ---------------------------------------------------------
B_numpy = A @ x

# ---------------------------------------------------------
# Verificação
# ---------------------------------------------------------
print("Resultado por linhas:     ", B_linhas)
print("Resultado por colunas:    ", B_colunas)
print("Resultado vetorizado:     ", B_vetorizado)
print("Resultado NumPy (A @ x):  ", B_numpy)

print("\nTodos iguais?",
      np.allclose(B_linhas, B_numpy) and
      np.allclose(B_colunas, B_numpy) and
      np.allclose(B_vetorizado, B_numpy))