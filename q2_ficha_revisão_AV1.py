motores = int(input("Informe o valor [0-3]: "))
sensores = int(input("Informe o valor [0-3]: "))
soma = motores + sensores
if soma == 0:
    print("Categoria: Exposição Passiva")
elif soma == 1:
    print("Categoria: Seguidor de linha iniciante")
elif soma == 2:
    print("Categoria: Labyrinth Explore")
elif soma == 3:
    print("Categoria: Sumô Leve")
elif soma == 4:
    print("Categoria: SUMÔ pESADO")
elif soma == 5:
    print("Categoria: Drone Terrestre")
elif soma == 6:
    print("Categoria: Autônomo Avançado")
else:
    print("Configuração fora dos limites da competição")
