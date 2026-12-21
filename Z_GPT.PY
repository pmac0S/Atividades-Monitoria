for letra in "python":
    print(letra)

# EXPLICAÇÃO DE FUNÇÃO DO GPT
def calcular_media(nota1, nota2):
    media = (nota1 + nota2) / 2
    print(media)
calcular_media(8, 6)
calcular_media(10, 8)
calcular_media(7, 5)


def verificar_numero(numero):
    if numero % 2 == 0:
        return "Par"
    else:
        return "Ímpar"

numero = int(input("Digite um número: "))

print(verificar_numero(numero))


numeros =[1, 2, 3, 4, 5, 6, 7, 8, 9]
pares =[]
for numero in numeros:
    if numero % 2 == 0:
        pares.append(numero)
print(pares)



def filtrar_pares(numeros):
    pares = []
    for numero in numeros:
        if numero % 2 == 0:
            pares.append(numero)
    return pares
print(filtrar_pares([1, 2, 3, 4, 5, 6, 7, 8, 9]))


# versão avançada
def filtrar_pares(numeros):
    return [n for n in numeros if n % 2 == 2]
