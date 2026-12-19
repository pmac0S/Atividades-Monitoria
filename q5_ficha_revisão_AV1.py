notas = []
nomes = []
for i in range (999999):
    adicionar = input("Deseja adicionar um novo aluno [SIM/NÃO]: ").upper()
    if adicionar == "NÃO" or adicionar == "NAO":
        break
    elif adicionar == "SIM":
        nome = input("Informe o nome completo do aluno: ").strip().title()
        nota = float(input("Informe a nota do aluno: "))
        if nota >= 7.0:
            notas.append(nota)
            nomes.append(nome)
        else:
            print("Aluno não elegível")
    else:
        print("Opção não identificada!")
for i in range(999999):
 print(f"Alunos aprovados: {nomes[i]} Nota: {notas[i]}\n")
