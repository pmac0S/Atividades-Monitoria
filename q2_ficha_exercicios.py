def classificarNota(p_nota):
        if p_nota >= 9.0:
            return "Excelente"
        elif p_nota >= 7.0:
            return "Aprovado"
        elif p_nota >= 5.0:
            return"Recuperação"
        else:
            return "Reprovado"
aprovados = 0
for i in range(1, 5):
    nota = float(input("informe a nota: "))
    resultado = classificarNota(nota)
    if nota >= 7:
         aprovados += 1
    print(f"Aluno {i} nota {nota} -> {resultado}")
print(f"Total de aprovados: {aprovados}")
