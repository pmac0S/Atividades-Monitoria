def escrever_votos():
    arquivo = open("votação.txt", "w", encoding="utf-8")

    for i in range(10):
        print("\n=== VOTAÇÃO ===")
        print("[1] - Star Wars")
        print("[2] - Star Trek")

        opcao = input("Informe o seu voto: ")

        try:
            arquivo.write(opcao + "\n")
        except TypeError:
            print("A função write() só aceita strings.")

    arquivo.close()


def apurar_votos():
    star_wars = 0
    star_trek = 0
    nulo = 0

    arquivo = open("votação.txt", "r", encoding="utf-8")

    for linha in arquivo:
        voto = linha.strip()

        if voto == "1":
            star_wars += 1
        elif voto == "2":
            star_trek += 1
        else:
            nulo += 1

    arquivo.close()

    if star_wars > star_trek:
        print(f"Mais votado: Star Wars com {star_wars} votos")
        print(f"Menos votado: Star Trek com {star_trek} votos")

    elif star_trek > star_wars:
        print(f"Mais votado: Star Trek com {star_trek} votos")
        print(f"Menos votado: Star Wars com {star_wars} votos")

    else:
        print(f"Empate! Ambos receberam {star_wars} votos")

    print(f"Votos nulos: {nulo}")


escrever_votos()
apurar_votos()
