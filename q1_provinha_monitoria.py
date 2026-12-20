# PROVINHA MONITORIA
# QUESTÃO 1
consumos = []

while len(consumos) < 8:
    try:
        consumo = float(input("Informe um valor: "))

        if consumo <= 0:
            print("Valor inválido!")
        else:
            consumos.append(consumo)

    except ValueError:
        print("Insira apenas números!")

soma = sum(consumos)
media = soma / len(consumos)
maior_gasto = max(consumos)

print(f"Soma total dos gastos: R$ {soma:.2f}")
print(f"Média dos gastos: R$ {media:.2f}")

for i in range(len(consumos)):
    if consumos[i] > 100:
        print(f"Posição do primeiro gasto acima de R$ 100: {i}")
        break
else:
    print("Nenhum gasto acima de R$100,00 foi encontrado")

print(f"Maior gasto registrado: R$ {maior_gasto:.2f}")
