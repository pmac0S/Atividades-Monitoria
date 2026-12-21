def media_geral(numeros):
    soma = 0
    positivos = 0

    for numero in numeros:
        soma += abs(numero)

        if numero > 0:
            positivos += 1

    if positivos == 0:
        return 0.0

    return soma / len(numeros)

print(media_geral([10, -5, 20, 0, -30]))
