# PROVA PYTHON TURMA B (2026.1)
# QUESTÃO 2
nomes = []
idades = []
while True:
    adicionar = input("Deseja adicionar um novo hópede? ").upper()
    if adicionar == "NAO" or adicionar == "NÃO":
        break
    elif adicionar == "SIM":
        nome = input("Informe o nome: ").strip().title()
        if nome in nomes:
            print("Hópede já cadastrado!")
        else:
            try:
                idade = int(input("Informe a idade: "))
                if idade < 0:
                    print("Insira um valor válido")
                elif idade < 18:
                    print("Hóspede não está apto para área exclusiva!")
                else:
                    nomes.append(nome)
                    idades.append(idade)
            except ValueError:
                print("Insira apenas números!")
    else:
        print("Opção inválida!")
minimo = min(idades)
indice = idades.index(minimo)
mais_novo = nomes[indice]
media = sum(idades) / len(idades)
print("Hóspedes aprovados:")
for i in range (len(nomes)):
    print(f"{nomes[i]} - {idades[i]} anos")
print(f"Hóspede mais novo: {mais_novo}")
print(f"Média de idade: {media:.2f} anos")
