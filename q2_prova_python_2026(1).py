# PROVA PYTHON TURMA A (2026.1)
# QUESTÃO 2
nomes = []
idades = []
while True:
    adicionar = input("Desejar adicionar um novo candidato [SIM/NÃO]: ").upper()
    if adicionar == "NAO" or adicionar == "NÃO":
        break
    elif adicionar == "SIM":
        nome = input("Informe o nome: ").strip().title()
        try:
            idade = int(input("Informe a idade: "))
            if idade < 0:
                print("Informe um valor positivo!")
            elif idade < 18:
                print("Candidato não apto ao voluntariado!")
            else:
                nomes.append(nome)
                idades.append(idade)
        except ValueError:
            print("Informe apenas números!")
    else:
        print("Opção inválida!")
minimo = min(idades)
indice = idades.index(minimo)
mais_novo = nomes[indice]
media = sum(idades) / len(idades)
print("Voluntários aprovados:")
for i in range(len(nomes)):
    print(f"{nomes[i]} - {idades[i]} anos")
print(f"Voluntário mais novo: {mais_novo}")
print(f"Média de idades: {media:.1f}")
