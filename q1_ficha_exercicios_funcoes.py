# FICHA DE EXERCICIOS PYTHON FUNÇÕES
# QUESTÃO 1
def calcularGorjeta(valor_conta, percentual_gorjeta):
    gorjeta = valor_conta * (percentual_gorjeta / 100) # realiza a operação matematica
    return gorjeta # retorna o calculo da gorjeta, no caso o resultado
valor = float(input("Informe o valor da conta: "))
percentual = int(input("Informe o percentual de gorjeta: "))
resultado = calcularGorjeta(valor, percentual) # estamos enviando os valores das variaveis "valor" "percentul" para os parametros da função
print(f"Gorjeta a pagar: R$ {resultado:.2f}")

# def: palavra reservada que significa definir
# calcularGorjeta: nome da função
# valor_conta: parametro da função
# valor_gorjeta: parametro da função
# : indica o inicio do bloco de codigo

# return não exibe o resultado no terminal, ele so retorna a função
# basicamente a função tem função de substituir valores e fazer calculo, apenas retornando o resultado desse calculo sem mostrar no terminal
