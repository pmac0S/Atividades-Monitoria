lista_nomes = []
lista_horas = []

while True:
    adicionar = input("Deseja adicionar um candidato [SIM/NÃO]: ").upper()
    if adicionar == "NAO" or adicionar == "NÃO":
        break
    elif adicionar == "SIM":
        nome = input("Informe o nome do estudante: ")
        horas = int(input("Informe as horas cumpridas: "))
        if horas < 400:
            print("Candidato não atinge a carga horária mínima.")
        else:
            lista_nomes.append(nome)
            lista_horas.append(horas)
    else:
        print("Opção inválida!")

if len(lista_horas) > 0:

    total = sum(lista_horas)
    maior_horas = max(lista_horas)
    indice = lista_horas.index(maior_horas)
    maior_bolsista = lista_nomes[indice]

    for i in range(len(lista_nomes)):
        print("\nBOLSISTAS ACEITOS:")
        print(f"{i+1}. {lista_nomes[i]} - {lista_horas[i]} horas")
        print(f"Candidato com o maior número de horas: {maior_bolsista}")
        print(f"Total acumulado de horas: {total} horas")
else:
    print("Nenhum candidato cadastrado!")
