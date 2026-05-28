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

print(bolha([9, 42, 21, 14, 25, 3, 19, 33, 45, 6]))