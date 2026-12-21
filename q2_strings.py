def analisar_comentario(texto):
    texto_minusculo = texto.lower()
    vogais = "aeiou"
    contador = 0
    for letra in texto_minusculo:
        if letra in vogais:
            contador += 1
    if contador >= 5:
        return("Comentário rico em vogais")
    else:
        return("Comentário simples")
comentario = input("Informe o comentario")
resultado = analisar_comentario(comentario)
print(f"classificação: {resultado}")
