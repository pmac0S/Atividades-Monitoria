# PROVA PYTHON TURMA B (2026.1)
# QUESTÃO 1
print("\n === MÁQUINA DE BRINDES ===")
try:
    botao_A = int(input("Informe um valor [0 - 5]: "))
    botao_B = int(input("Informe um valor [0 - 5]: "))
    soma = botao_A + botao_B
    if soma < 0:
        print("Informe um valor positivo!")
    elif soma == 0:
        print("ADESIVO")
    elif soma == 1:
        print("CHAVEIRO")
    elif soma == 2:
        print("CANETA")
    elif soma == 3:
        print("BLOCO DE NOTAS")
    elif soma == 4:
        print("CANECA")
    elif soma == 5:
        print("CAMISETA")
    elif soma == 6:
        print("BONÉ")
    elif soma == 7:
        print("MOCHILA")
    else:
        print("Combinação inválida!")
except ValueError:
    print("Informe apenas digitos!")
