nomes = []
idades = []

quantidade = int(input("Informe a quantidade de funcionários aptos a aposentadoria: "))

while quantidade <= 0:
    quantidade = int(input("Informe uma quantidade válida: "))

while len(nomes) < quantidade:
    nome_completo = input(f"Informe o nome do {len(nomes)+1}º funcionário: ")
    idade = int(input(f"Informe a idade do {len(nomes)+1}º funcionário: "))

    if idade >= 60:
        nomes.append(nome_completo)
        idades.append(idade)
    else:
        print("Funcionário não está apto para aposentadoria!")

media = sum(idades) / len(idades)
idoso = max(idades)
indice = idades.index(idoso)
mais_idoso = nomes[indice]

for i in range(len(nomes)):
    print(f"Nome: {nomes[i]}\tIdade: {idades[i]} anos")

print(f"\nFuncionário mais antigo: {mais_idoso}")
print(f"Média de idades das aposentadorias: {media:.2f} anos")
