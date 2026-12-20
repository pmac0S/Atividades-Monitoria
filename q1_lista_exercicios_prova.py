arquivo = open("nomes.txt", "w", encoding="utf-8")
dicionario = {}
while True:
    print("\n=== MENU ===")
    print("[1] - Cadastrar nome")
    print("[2] - Listar nomes")
    print("[3] - Atualizar nome")
    print("[4] - Excluir nome")
    print("[5] - Sair")
    opcao = int(input("Digite uma opção: "))
    if opcao == 5:
        print("Saindo")
        break
    elif opcao == 1:
        cadastrar = input("Informe o nome: ").title()
        if cadastrar in dicionario:
            print("Nome já cadastrado")
        else:
            sobrenome = input("Informe o sobrenome: ").title()
            dicionario[cadastrar] = sobrenome
            arquivo.write("Cadastro realizado com suceso!")
    elif opcao == 2:
        arquivo.write(f"{dicionario}")
    elif opcao == 3:
        atualizar = input("Informe o nome que deseja atualizar: ")
        if atualizar in dicionario:
            novo_nome = input("Informe o novo nome: ")
            novo_sobrenome = input("informe o novo sobrenome: ")
            del dicionario[atualizar]
            dicionario[novo_nome] = novo_sobrenome
            arquivo.write("Atualização concluída com sucesso!")
        else:
            print("Usuário não identificado")
    elif opcao == 4:
        excluir = input("Informe o nome que deseja excluir: ")
        if excluir in dicionario:
            del dicionario[excluir]
            arquivo.write("Usuário excluído com suceso!")
        else:
            print("Usuário não identificado!")
    else:
        print("Opção inválida!")
arquivo.close()
