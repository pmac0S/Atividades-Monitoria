def cadastrar_atletas():
    arquivo = open("atletas.txt", "w", encoding="utf-8")

    for i in range(1, 6):
        print(f"\nAtleta {i}")

        identificacao = input("Identificação: ")
        nome = input("Nome completo: ").strip()
        modalidade = input("Modalidade: ").upper().strip()

        nome = nome.replace(" ", "_")

        arquivo.write(f"{identificacao} {nome} {modalidade}\n")

    arquivo.close()


def agrupar_atletas():
    modalidades = {
        "100M": [],
        "200M": [],
        "SALTO": [],
        "ARREMESSO": [],
        "REVEZAMENTO": []
    }

    arquivo = open("atletas.txt", "r", encoding="utf-8")

    for linha in arquivo:
        dados = linha.strip().split()

        identificacao = dados[0]
        nome = dados[1].replace("_", " ")
        modalidade = dados[2]

        if modalidade in modalidades:
            modalidades[modalidade].append(f"{identificacao} - {nome}")

    arquivo.close()

    for modalidade in modalidades:
        print(f"\n{modalidade}")

        for atleta in modalidades[modalidade]:
            print(atleta)


cadastrar_atletas()
agrupar_atletas()
