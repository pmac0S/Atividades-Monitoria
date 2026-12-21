# FICHA MONITORIA DE STRINGS
# QUESTÃO 1
def gerar_cracha(nome_completo):
    print(f"Nome formatado: {nome_completo.upper()}")
    print(f"Total de caracteres: {len(nome_completo)}")
    print(f"Primeira letra: {nome_completo[0]}")
    print(f"Última letra: {nome_completo[-1]}")
nome = input("Informe o nome: ")
gerar_cracha(nome)
