def kesimo_menor_duas_listas(u, v, k):
    i = 0
    j = 0

    while True:
        if i == len(u):
            return v[j + k - 1]

        if j == len(v):
            return u[i + k - 1]

        if k == 1:
            return min(u[i], v[j])

        passo = k // 2

        novo_i = min(i + passo, len(u)) - 1
        novo_j = min(j + passo, len(v)) - 1

        if u[novo_i] <= v[novo_j]:
            removidos = novo_i - i + 1
            i = novo_i + 1
            k -= removidos
        else:
            removidos = novo_j - j + 1
            j = novo_j + 1
            k -= removidos


def mediana_duas_listas_ordenadas(u, v):
    if len(u) != len(v):
        raise ValueError("As duas listas devem ter o mesmo tamanho.")

    n = len(u)

    if n == 0:
        return None

    return kesimo_menor_duas_listas(u, v, n)

u = [1, 3, 6, 7, 10]
v = [11, 15, 17, 19, 21]

print(mediana_duas_listas_ordenadas(u, v))