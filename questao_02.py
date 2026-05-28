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


def processo_dois_tercos(vetor):
    n = len(vetor)

    if n % 3 != 0:
        raise ValueError("O tamanho da lista deve ser múltiplo de 3.")

    terco = n // 3
    dois_tercos = 2 * terco

    lista = vetor.copy()

    lista[:dois_tercos] = bolha(lista[:dois_tercos])
    lista[terco:] = bolha(lista[terco:])
    lista[:dois_tercos] = bolha(lista[:dois_tercos])

    return lista



v = [9, 8, 7, 6, 5, 4, 3, 2, 1]

print(processo_dois_tercos(v))