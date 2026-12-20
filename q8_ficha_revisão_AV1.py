nomes_projetos = []
quantidade_alunos = []
while True:
    cadastrar = input("Deseja cadastrar [SIM/NÃO]: ").upper()
    if cadastrar == "NAO" or cadastrar == "não":
        break
    elif cadastrar == "SIM":
        nome = input("Digite o nome do projeto: ")
        quantidade = int(input("Digite a quantidade de alunos: "))
        if quantidade < 3:
            print("Projeto não elegível para fomento (mínimo de 3 integrantes)")
        else:
            nomes_projetos.append(nome)
            quantidade_alunos.append(quantidade)
    else:
        print("Opção inválida!")

if len(quantidade_alunos) > 0: #if len(quantidade_alunos) > 0:

    media = sum(quantidade_alunos) / len(quantidade_alunos)
    maior = max(quantidade_alunos)
    indice = quantidade_alunos.index(maior) # troquei. indice = quantidade_alunos.index(maior)
    mais_integrantes = nomes_projetos[indice] # fez errado. mais_integrantes = nomes_projetos[indice]

    for i in range(len(nomes_projetos)):
        print("\nProjetos aprovados para fomento")
        print(f"{i+1}. {nomes_projetos[i]} - {quantidade_alunos[i]} alunos")
    print(f"\nProjeto com maior número de aluno: {mais_integrantes}")
    print(f"Média de alunos por projetos aprovado: {media} alunos")
else:
    print("Nenhum projeto cadastrado!")
