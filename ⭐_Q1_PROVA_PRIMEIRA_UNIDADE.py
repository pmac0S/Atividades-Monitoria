consumo = [0, 0, 0]

registro = int(input("Quantidade de registros de consumo: "))

for i in range(registro):
    litros = int(input("Digite a quantidade de água consumida: "))
    bloco = input("Digite o bloco (A, B, C): ").upper()

    if bloco == "A":
        consumo[0] += litros

    elif bloco == "B":
        consumo[1] += litros

    elif bloco == "C":
        consumo[2] += litros

    else:
        print("Bloco não identificado")

total = sum(consumo)

if total > 0:
    percentual_A = consumo[0] * 100 / total
    percentual_B = consumo[1] * 100 / total
    percentual_C = consumo[2] * 100 / total
else:
    percentual_A = 0
    percentual_B = 0
    percentual_C = 0

print(f"\nTotal de litros consumidos: {total}")
print(f"Total de consumo do bloco A: {consumo[0]}")
print(f"Total de consumo do bloco B: {consumo[1]}")
print(f"Total de consumo do bloco C: {consumo[2]}")

print(f"Percentual do bloco A: {percentual_A:.2f}%")
print(f"Percentual do bloco B: {percentual_B:.2f}%")
print(f"Percentual do bloco C: {percentual_C:.2f}%")
