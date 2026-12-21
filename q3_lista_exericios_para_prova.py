def escrever_nomes():
    arquivo = open("nomes.txt", "w", encoding="utf-8")

    while True:
        nome = input("Digite um nome ou Sair: ").strip().lower()

        if nome == "sair":
            break

        arquivo.write(nome + "\n")

    arquivo.close()


def verificar_repetidos():
    contagem = {}

    arquivo = open("nomes.txt", "r", encoding="utf-8")

    for linha in arquivo:
        nome = linha.strip()

        if nome in contagem:
            contagem[nome] += 1

        else:
            contagem[nome] = 1

    arquivo.close()

    for nome in contagem:
        if contagem[nome] > 1:
            print(f"{nome}: {contagem[nome]} vezes")


escrever_nomes()
verificar_repetidos()
