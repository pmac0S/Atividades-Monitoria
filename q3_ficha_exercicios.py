def celsiusParaFahrenheit (celsius):
    p_farenheit = [celsius * (9 / 5)] + 32
    return p_farenheit

def fahrenheitParaCelsius (fahrenheit):
    p_celsius = (fahrenheit - 32) * 5 / 9
    return p_celsius

for i in range(3):
    print("\nTERMOMETRO")
    print("[1] - Celsius para Fahrenheit")
    print("[2] - Fahrenheit para Celsius")
    opcao = input("Informe a opção: ")
    if opcao == "1":
        valor = float(input("Informe a temperatura em C: "))
        resultado = celsiusParaFahrenheit(valor)
        print(f"{resultado:.1f} F")
    elif opcao == 2:
        valor = float(input("Informe a temperatura em F: "))
        resultado = fahrenheitParaCelsius(valor)
        print(f"{resultado:.1f} C")
    else:
        print("Opção inválida")
