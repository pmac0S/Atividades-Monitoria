
nomes = []
idades = []

while True:
    cadastrar = input("Deseja cadastrar um participante [SIM/NÃO]: ").upper()

    if cadastrar == "NÃO" or cadastrar == "NAO":
        break

    elif cadastrar == "SIM":
        nome = input("Informe o nome do participante: ")
        idade = int(input("Informe a idade do participante: "))

        if idade < 16:
            print("Participante não atende à idade mínima.")
        else:
            nomes.append(nome)
            idades.append(idade)

    else:
        print("Opção não identificada!")

if len(idades) > 0:
    mais_novo = min(idades)
    mais_velho = max(idades)

    indice1 = idades.index(mais_velho)
    indice2 = idades.index(mais_novo)

    aluno_velho = nomes[indice1]
    aluno_novo = nomes[indice2]

    media = sum(idades) / len(idades)

    print("\nParticipantes credenciados:")

    for i in range(len(nomes)):
        print(f"{i+1}. {nomes[i]} - {idades[i]} anos")

    print(f"\nMais velho: {aluno_velho}")
    print(f"Mais novo: {aluno_novo}")
    print(f"Média: {media:.1f} anos")

else:
    print("Nenhum participante foi credenciado.")
