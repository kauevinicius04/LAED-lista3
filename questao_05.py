def linhas_iguais_matriz(matriz):
    linhas_vistas = {}

    for i, linha in enumerate(matriz):
        linha_como_tupla = tuple(linha)

        if linha_como_tupla in linhas_vistas:
            primeira_posicao = linhas_vistas[linha_como_tupla] + 1
            segunda_posicao = i + 1

            return True, f"Sim, as linhas {primeira_posicao} e {segunda_posicao} são exatamente iguais."

        linhas_vistas[linha_como_tupla] = i

    return None



matriz = [
    [3, 9, 4, 2, 4, 1, 8, 5, 1],
    [1, 2, 3, 4, 5, 6, 7, 8, 9],
    [5, 8, 2, 3, 9, 8, 4, 1, 7],
    [8, 3, 4, 2, 3, 1, 3, 9, 4],
    [3, 7, 2, 9, 4, 2, 1, 2, 3],
    [7, 5, 3, 1, 2, 4, 5, 8, 2],
    [4, 7, 3, 6, 5, 1, 9, 3, 2],
    [1, 5, 3, 2, 9, 8, 7, 6, 5],
    [3, 9, 4, 2, 4, 1, 8, 5, 1]
]

print(linhas_iguais_matriz(matriz))