def valorPrestacao(valor, dias):
    if dias == 0:
        return valor
    else:
        return valor + (valor * 0.10) + (valor * 0.02 * dias)


total = 0
atrasados = 0

for i in range(1, 6):
    print(f"\nCliente {i}")

    while True:
        try:
            valor = float(input("Informe o valor da prestação: "))
            dias = int(input("Informe os dias em atraso: "))

            if valor > 0 and dias >= 0:
                break
            else:
                print("Valores inválidos!")

        except ValueError:
            print("Informe apenas números!")

    resultado = valorPrestacao(valor, dias)

    if dias > 0:
        atrasados += 1

    total += resultado

    print(f"Valor a pagar: R$ {resultado:.2f}")

print(f"\nTotal arrecadado: R$ {total:.2f}")
print(f"Clientes em atraso: {atrasados}")
