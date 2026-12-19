seletor1= int(input("Informe o primeiro seletor: "))
seletor2 = int(input("Informe o segundo seletor: "))
sub = seletor1 - seletor2
if sub == 0:
    print("Efeito ativado: Bypass")
elif sub == 1:
    print("Efeito ativado: Overdrive")
elif sub == 2:
    print("Efeito ativado: Delay Digital")
elif sub == 3:
    print("eEfeito ativado: Chorus Estéreo")
elif sub == 4:
    print("Efeito ativado: Reverb de Mola ")
else:
    print("Posição de seletor inválida")
