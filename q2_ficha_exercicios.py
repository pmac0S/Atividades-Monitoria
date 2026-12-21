def classificarNota(p_nota):
    try:
        if p_nota == 9.0 or p_nota == 10:
            return "Excelente"
        elif p_nota >= 7.0:
            return "Aprovado"
        elif p_nota >= 5.0:
            return"Recuperação"
        elif p_nota < 5:
            return "Reprovado"
        elif p_nota > 10:
            return("Número inválido!")
        else:
            return "Número inválido"
    except ValueError:
        print("Informe apenas números!")
for i in range(4):
    nota = float(input("informe a nota: "))
    resultado = classificarNota(nota)
    print(f"{resultado}")
