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
