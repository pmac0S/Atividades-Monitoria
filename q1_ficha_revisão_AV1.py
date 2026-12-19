# questão 1 da ficha de revisão da AV1
botao1 = int(input("Informe o primeiro botão [0-5]: "))
botao2 = int(input("Informe o segundo botão [0-7]: "))
resultado = botao1 + botao2
if resultado == 0:
    print("Compartimento liberado: 0 - PISTA OCULTA")
elif resultado == 1:
    print("Compartimento liberado: 1 - CHAVE BRONZE")
elif resultado == 2:
    print("Compartimento liberado: 2 - MAPA DO TESOURO")
elif resultado == 3:
    print("Compartimento liberado: 3 - LANTERNA UV")
elif resultado == 4:
    print("Compartimento liberado: 4 - CRIPTOENIGMA")
elif resultado == 5:
    print("Compartimento liberado: 5 - CHAVE PRATA")
elif resultado == 6:
    print("Compartimento liberado: 6 - FERRAMENTA")
elif resultado == 7:
    print("Compartimento liberado: 7 - CHAVE OURO")
else:
    print("Combinação de botões ou soma inválida")
