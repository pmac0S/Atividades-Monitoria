# PROVA PYTHON TURMA A (2026.1)
# QUESTÃO 1
print("\n === CINEMA === \n")
try:
    botao_1 = int(input("Informe um valor [0 - 5]: "))
    botao_2 = int(input("Informe um valor [0 - 5]: "))
    soma = botao_1 + botao_2
    if soma < 0:
        print("Informe valores positivos")
    elif soma == 0:
        print("SOM DE PORTA")
    elif soma == 1:
        print("PASSOS")
    elif soma == 2:
        print("TROVÃO")
    elif soma == 3:
        print("EXPLOSÃO")
    elif soma == 4:
        print("VIDRO QUEBRANDO")
    elif soma == 5:
        print("RISADA")
    elif soma == 6:
        print("GRITO")
    elif soma == 7:
        print("APLAUSOS")
    else:
        print("Combinação inválida!")
except ValueError:
    print("Informe apenas números!")
