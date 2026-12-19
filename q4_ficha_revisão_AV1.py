sensor1 = float(input("Informe o valor do sensor 1: "))
sensor2 = float(input("Informe o valor do sensor 2: "))

if sensor1 < 0 or sensor1 > 5 or sensor2 < 0 or sensor2 > 5:
    print("Erro: Sensor com leitura fora de escala")

else:
    media = (sensor1 + sensor2) / 2

    if media <= 1.5:
        print("Status: Estado de Normalidade")
    elif media <= 3.0:
        print("Status: Aviso de Atenção")
    elif media <= 4.5:
        print("Status: Alerta Amarelo")
    else:
        print("Status: Alerta Vermelho (Evacuação)")
