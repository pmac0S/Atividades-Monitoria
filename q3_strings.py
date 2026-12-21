

def verificar_enigma(frase):
    frase_limpa = frase.replace(" ", "").lower()

    frase_invertida = frase_limpa[::-1]

    if frase_limpa == frase_invertida:
        return True
    else:
        return False

entrada_usuario = input("Digite a frase secreta: ")

if verificar_enigma(entrada_usuario):
    print("A frase é um palíndromo válido. Enigma resolvido!")
else:
    print("Atenção: A frase não é um palíndromo. Tente novamente.")
