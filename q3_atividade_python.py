abastecimento = 0
total_arrecadado = 0
while True:
    valor = float(input("Informe o valor: "))
    if valor == 0 or valor < 0:
        break
    else:
        abastecimento += 1
        total_arrecadado += valor
        media = total_arrecadado / abastecimento
print(f"média: {media:.2f}")
print(f"Total de abastecimento: {abastecimento}")
print(f"Valor total arrecadado: {total_arrecadado:.2f}")
