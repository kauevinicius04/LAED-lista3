def bolha(vetor):
    lista = vetor.copy()

    for fim in range(len(lista) - 1, 0, -1):
        trocou = False

        for i in range(fim):
            if lista[i] > lista[i + 1]:
                lista[i], lista[i + 1] = lista[i + 1], lista[i]
                trocou = True

        if not trocou:
            break

    return lista


def ordenar_com_particao_e_bolha(vetor):
    if len(vetor) == 0:
        return []

    pivo = vetor[0]

    menores = []
    iguais = []
    maiores = []

    for valor in vetor:
        if valor < pivo:
            menores.append(valor)
        elif valor > pivo:
            maiores.append(valor)
        else:
            iguais.append(valor)

    menores = bolha(menores)
    maiores = bolha(maiores)

    return menores + iguais + maiores

print(bolha([9, 42, 21, 14, 25, 3, 19, 33, 45, 6]))