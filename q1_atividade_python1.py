# atividade python 1
preco = float(input("Informe o preço (R$): "))
quantidade = int(input("Informe a quantidade: "))
total = preco * quantidade
if quantidade >= 500:
    total = total - (total * 0.3)
print(f"Valor a pagar: R${total}")
