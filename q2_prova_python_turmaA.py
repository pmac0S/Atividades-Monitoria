# PROVA PYTHON TURMA A
# QUESTÃO 2
nomes = []
idades = []
while True:
    adicionar = input("Deseja adicionar um novo aluno [SIM/NÃO]: ").upper()
    if adicionar == "NAO" or adicionar == "NÃO":
        break
    elif adicionar == "SIM":
        nome = input("Informe o nome do aluno: ").strip().title()
        try:
            idade = int(input("Informe a idade do aluno: "))
            if idade < 0:
                print("Informe um número positivo!")
            elif idade < 18:
                print("Aluno não está apto para intercambio!")
            else:
                print("Aluno cadastrado para intercãmbio!")
                nomes.append(nome)
                idades.append(idade)
        except ValueError:
            print("Informe apenas números!")
    else:
        print("Opção inválidada!")
media = sum(idades) / len(idades)
maximo = max(idades)
indice = idades.index(maximo)
mais_velho = nomes[indice]
for i in range(len(nomes)):
    print(f"Nome: {nomes[i]}\tIdade: {idades[i]} anos")
print(f"A média de idades: {media:.2f}")
print(f"O aluno mais velho: {mais_velho}")
