notas = []
nomes = []

while True:
    adicionar = input("Deseja adicionar um novo aluno [SIM/NÃO]: ").strip().upper()

    if adicionar == "NÃO" or adicionar == "NAO":
        break

    elif adicionar == "SIM":
        nome = input("Informe o nome completo do aluno: ").strip().title()
        nota = float(input("Informe a nota do aluno: "))

        if nota >= 7.0:
            notas.append(nota)
            nomes.append(nome)
        else:
            print("Aluno não elegível!")

    else:
        print("Opção não identificada!")

# # # #
if len(nomes) > 0:

    print("\nEquipe aprovada:")

    for i in range(len(nomes)):
        print(f"{i+1}. {nomes[i]} - Nota: {notas[i]}")

    maior = max(notas)
    indice = notas.index(maior)
    melhor_aluno = nomes[indice]

    media = sum(notas) / len(notas)

    print(f"\nAluno com maior nota: {melhor_aluno}")
    print(f"Média de notas da equipe: {media:.2f}")

else:
    print("Nenhum aluno aprovado!")
