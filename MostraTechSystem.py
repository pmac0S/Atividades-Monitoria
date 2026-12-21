# MOSTRA TECH SYSTEM — resolução do Ultimato de Fundamentos de Programação
# Pedro Ataide | Revisão AV1 + AV2
# Programa didático: Python 3, sem bibliotecas externas, classes ou eval().
# Execute em uma pasta própria: os arquivos TXT são criados nessa pasta.
# A autenticação é fictícia; não use os dados ou a senha em produção.

# ============================================================
# 0. UTILIDADES E VALIDAÇÕES
# ============================================================

def titulo(texto):
    print("\n" + "=" * 58)
    print(texto.center(58))
    print("=" * 58)


def ler_texto(mensagem, nome=False):
    while True:
        texto = input(mensagem).strip()
        if not texto or ";" in texto:
            print("Digite um texto não vazio e sem ponto e vírgula.")
        elif nome and (not any(c.isalpha() for c in texto)
                       or any(not (c.isalpha() or c in " -'") for c in texto)):
            print("Digite um nome válido, sem números.")
        else:
            return texto


def ler_int(mensagem, minimo=None, maximo=None):
    while True:
        try:
            valor = int(input(mensagem))
        except ValueError:
            print("Digite um número inteiro válido.")
        else:
            if ((minimo is not None and valor < minimo)
                    or (maximo is not None and valor > maximo)):
                print("Valor fora do intervalo permitido.")
            else:
                return valor


def ler_float(mensagem, minimo=None, maximo=None, positivo=False):
    while True:
        try:
            valor = float(input(mensagem).strip().replace(",", "."))
        except ValueError:
            print("Digite um número válido.")
        else:
            if valor != valor or abs(valor) == float("inf"):
                print("Digite um número finito.")
            elif ((minimo is not None and valor < minimo)
                  or (maximo is not None and valor > maximo)
                  or (positivo and valor <= 0)):
                print("Valor fora do intervalo permitido.")
            else:
                return valor


def escolher(mensagem, opcoes):
    while True:
        opcao = input(mensagem).strip().upper()
        if opcao in opcoes:
            return opcao
        print("Opção inválida!")


def confirmar(mensagem="Deseja continuar? [S/N]: "):
    return escolher(mensagem, ("S", "SIM", "N", "NAO", "NÃO")) in ("S", "SIM")


def dinheiro(valor):
    return f"R$ {valor:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")


def ler_linhas(caminho):
    try:
        with open(caminho, "r", encoding="utf-8") as arquivo:
            return [linha.rstrip("\n\r") for linha in arquivo.readlines()]
    except FileNotFoundError:
        return []
    except (OSError, UnicodeError) as erro:
        print(f"Não foi possível ler {caminho}: {erro}")
        return None


def escrever_linhas(caminho, linhas, modo="w"):
    try:
        # Validação antes de abrir em modo w, para não truncar por TypeError.
        if not all(isinstance(linha, str) for linha in linhas):
            raise TypeError("write() aceita somente strings.")
        with open(caminho, modo, encoding="utf-8") as arquivo:
            for linha in linhas:
                arquivo.write(linha + "\n")
    except (OSError, UnicodeError, TypeError) as erro:
        print(f"Falha ao gravar {caminho}: {erro}")
        return False
    else:
        return True


def mostrar_arquivo(caminho):
    try:
        with open(caminho, "r", encoding="utf-8") as arquivo:
            texto = arquivo.read()
        print(texto if texto.strip() else "Arquivo vazio.")
    except FileNotFoundError:
        print("Arquivo ainda não existe.")
    except (OSError, UnicodeError) as erro:
        print(f"Erro ao ler arquivo: {erro}")


def extremos(lista):
    # Sem min() e max().
    if not lista:
        return []
    menor = maior = lista[0]
    for numero in lista:
        if numero < menor:
            menor = numero
        if numero > maior:
            maior = numero
    return [menor, maior]


def media(lista):
    return sum(lista) / len(lista) if lista else None


def estatisticas(lista, monetario=False):
    if not lista:
        print("Nenhum dado registrado.")
        return
    menor, maior = extremos(lista)
    formatar = dinheiro if monetario else lambda x: f"{x:.2f}"
    print(f"Quantidade: {len(lista)}")
    print(f"Total: {formatar(sum(lista))}")
    print(f"Média: {formatar(media(lista))}")
    print(f"Maior: {formatar(maior)} | Menor: {formatar(menor)}")


def maiores_indices(lista):
    if not lista:
        return []
    maior = extremos(lista)[1]
    return [i for i in range(len(lista)) if lista[i] == maior]


# ============================================================
# 1. CONTROLE DE ACESSO E EQUIPAMENTOS
# ============================================================

def autenticar():
    titulo("MOSTRA TECH — AUTENTICAÇÃO DIDÁTICA")
    for tentativa in range(1, 4):
        codigo = input("Código: ").strip()
        if codigo != "1234":
            print("Usuário inválido!")
        else:
            senha = input("Senha: ").strip()
            if senha != "9999":
                print("Senha incorreta!")
            else:
                print("Acesso permitido.")
                return True
        print(f"Tentativas restantes: {3 - tentativa}")
    print("Acesso bloqueado. Programa encerrado.")
    return False


def celsius_para_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def fahrenheit_para_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


def classificar_temperatura(temperatura):
    if temperatura < 10:
        return "Muito fria"
    elif temperatura <= 23:
        return "Moderada"
    else:
        return "Muito quente"


def classificar_risco(media_risco):
    if media_risco <= 1.5:
        return "Normalidade"
    elif media_risco <= 3:
        return "Atenção"
    elif media_risco <= 4.5:
        return "Alerta amarelo"
    else:
        return "Alerta vermelho"


def controle_equipamentos():
    equipamentos = ("Iluminação", "Arduino", "Projetor", "Impressora 3D",
                    "Computador", "Caixa de som", "Robô", "Bancada Rítmica")
    while True:
        titulo("CONTROLE DE EQUIPAMENTOS")
        print("[1] Painel de botões\n[2] Monitoramento ambiental"
              "\n[3] Conversões de temperatura\n[4] Seletor de áudio\n[0] Voltar")
        opcao = escolher("Opção: ", ("1", "2", "3", "4", "0"))
        if opcao == "0":
            break
        elif opcao == "1":
            a = ler_int("Primeiro botão (0–5): ", 0, 5)
            b = ler_int("Segundo botão (0–5): ", 0, 5)
            if 0 <= a + b <= 7:
                print("Equipamento ativado:", equipamentos[a + b])
            else:
                print("Combinação inválida.")
        elif opcao == "2":
            a = ler_float("Risco do sensor 1 (0–5): ", 0, 5)
            b = ler_float("Risco do sensor 2 (0–5): ", 0, 5)
            risco = (a + b) / 2
            print(f"Risco médio: {risco:.2f} — {classificar_risco(risco)}")
            temperatura = ler_float("Temperatura em Celsius: ")
            print(classificar_temperatura(temperatura))
        elif opcao == "3":
            for i in range(3):
                escolha = escolher("[1] C -> F [2] F -> C: ", ("1", "2"))
                valor = ler_float("Temperatura: ")
                if escolha == "1":
                    print(f"{celsius_para_fahrenheit(valor):.2f} °F")
                else:
                    print(f"{fahrenheit_para_celsius(valor):.2f} °C")
        else:
            a = ler_int("Seletor 1 (0–4): ", 0, 4)
            b = ler_int("Seletor 2 (0–4): ", 0, 4)
            efeitos = ("Som limpo", "Overdrive", "Delay", "Chorus", "Reverb")
            print("Efeito:", efeitos[abs(a - b)])


# ============================================================
# 2. PARTICIPANTES — LISTAS PARALELAS E PERSISTÊNCIA
# ============================================================

ARQ_PARTICIPANTES = "participantes.txt"
MODALIDADES = ("PROGRAMACAO", "ROBOTICA", "DESIGN",
               "CIBERSEGURANCA", "INTELIGENCIA ARTIFICIAL")
CAMPOS = ("matriculas", "nomes", "idades", "notas", "horas", "modalidades")


def participantes_vazios():
    return {campo: [] for campo in CAMPOS}


def registro_valido(matricula, nome, idade, nota, horas, modalidade):
    return (bool(matricula) and matricula.isdigit() and bool(nome)
            and any(c.isalpha() for c in nome)
            and idade >= 18 and 7 <= nota <= 10 and horas >= 0
            and modalidade in MODALIDADES)


def carregar_participantes():
    dados = participantes_vazios()
    linhas = ler_linhas(ARQ_PARTICIPANTES)
    if linhas is None:
        return None
    for linha in linhas:
        try:
            matricula, nome, idade, nota, horas, modalidade = linha.split(";")
            idade, nota, horas = int(idade), float(nota), int(horas)
            if (not registro_valido(matricula, nome, idade, nota, horas, modalidade)
                    or matricula in dados["matriculas"]):
                raise ValueError("registro inválido ou duplicado")
        except ValueError:
            print("Aviso: registro inválido ignorado em participantes.txt.")
        else:
            valores = (matricula, nome, idade, nota, horas, modalidade)
            for i in range(len(CAMPOS)):
                dados[CAMPOS[i]].append(valores[i])
    return dados


def linha_participante(dados, indice):
    return ";".join(str(dados[campo][indice]) for campo in CAMPOS)


def salvar_participantes(dados):
    linhas = [linha_participante(dados, i)
              for i in range(len(dados["nomes"]))]
    return escrever_linhas(ARQ_PARTICIPANTES, linhas)


def escolher_modalidade():
    for i in range(len(MODALIDADES)):
        print(f"[{i + 1}] {MODALIDADES[i]}")
    return MODALIDADES[ler_int("Modalidade: ", 1, len(MODALIDADES)) - 1]


def ler_matricula(dados, ignorar=None):
    while True:
        matricula = ler_texto("Matrícula: ")
        if not matricula.isdigit():
            print("A matrícula deve conter apenas dígitos.")
        elif matricula in dados["matriculas"] and matricula != ignorar:
            print("Matrícula já cadastrada.")
        else:
            return matricula


def solicitar_participante(dados, ignorar=None):
    nome = ler_texto("Nome completo: ", nome=True)
    idade = ler_int("Idade: ", 0)
    matricula = ler_matricula(dados, ignorar)
    nota = ler_float("Nota acadêmica (0–10): ", 0, 10)
    horas = ler_int("Horas complementares: ", 0)
    modalidade = escolher_modalidade()
    if idade < 18 or nota < 7:
        print("Candidato não elegível: mínimo de 18 anos e média 7.")
        return None
    return (matricula, nome, idade, nota, horas, modalidade)


def registrar_recusa():
    escrever_linhas("recusas.txt", ["1"], "a")


def cadastrar_participante(dados):
    registro = solicitar_participante(dados)
    if registro is None:
        registrar_recusa()
        return False
    linha = ";".join(str(valor) for valor in registro)
    if escrever_linhas(ARQ_PARTICIPANTES, [linha], "a"):
        # Só modifica as listas se o registro foi persistido.
        for i in range(len(CAMPOS)):
            dados[CAMPOS[i]].append(registro[i])
        print("Participante cadastrado.")
        return True
    return False


def listar_participantes(dados):
    if not dados["nomes"]:
        print("Nenhum participante cadastrado.")
        return
    for i in range(len(dados["nomes"])):
        print(f"[{i}] {dados['matriculas'][i]} | {dados['nomes'][i]} | "
              f"{dados['idades'][i]} anos | nota {dados['notas'][i]:.2f} | "
              f"{dados['horas'][i]}h | {dados['modalidades'][i]}")


def indice_participante(dados):
    listar_participantes(dados)
    if not dados["nomes"]:
        return None
    indice = ler_int("Índice do participante: ", 0)
    try:
        dados["nomes"][indice]
    except IndexError:
        print("Índice inexistente.")
        return None
    else:
        return indice


def atualizar_participante(dados):
    indice = indice_participante(dados)
    if indice is None:
        return
    registro = solicitar_participante(dados, dados["matriculas"][indice])
    if registro is None:
        print("Atualização recusada; os dados anteriores foram conservados.")
        return
    copia = {campo: dados[campo][:] for campo in CAMPOS}
    for i in range(len(CAMPOS)):
        copia[CAMPOS[i]][indice] = registro[i]
    if salvar_participantes(copia):
        for campo in CAMPOS:
            dados[campo][:] = copia[campo]
        print("Participante atualizado.")


def excluir_participante(dados):
    indice = indice_participante(dados)
    if indice is None or not confirmar("Confirma exclusão? [S/N]: "):
        return
    copia = {campo: dados[campo][:] for campo in CAMPOS}
    for campo in CAMPOS:
        copia[campo].pop(indice)
    if salvar_participantes(copia):
        for campo in CAMPOS:
            dados[campo][:] = copia[campo]
        print("Participante excluído.")


def consultar_participante(dados):
    busca = ler_texto("Nome ou matrícula: ").lower()
    encontrados = []
    for i in range(len(dados["nomes"])):
        if (dados["nomes"][i].lower() == busca
                or dados["matriculas"][i] == busca):
            encontrados.append(i)
    if not encontrados:
        print("Participante não encontrado.")
    else:
        for i in encontrados:
            print(linha_participante(dados, i))


def listar_modalidades(dados):
    for modalidade in MODALIDADES:
        print("\n" + modalidade)
        quantidade = 0
        for i in range(len(dados["modalidades"])):
            if dados["modalidades"][i] == modalidade:
                print(dados["nomes"][i], "-", dados["matriculas"][i])
                quantidade += 1
        print("Total:", quantidade)


def relatorio_participantes(dados):
    listar_participantes(dados)
    recusas = ler_linhas("recusas.txt")
    print("Aprovados atualmente cadastrados:", len(dados["nomes"]))
    print("Recusas registradas:", len(recusas) if recusas is not None else "indisponível")
    if not dados["nomes"]:
        return
    idades, notas = dados["idades"], dados["notas"]
    print(f"Média de idade: {media(idades):.2f}")
    print(f"Média acadêmica: {media(notas):.2f}")
    for rotulo, valores, alvo in (
        ("Mais velho", idades, max(idades)), ("Mais novo", idades, min(idades)),
        ("Maior nota", notas, max(notas)), ("Menor nota", notas, min(notas))
    ):
        nomes = [dados["nomes"][i] for i in range(len(valores)) if valores[i] == alvo]
        print(f"{rotulo}: {', '.join(nomes)} ({alvo})")
    nomes_ordenados = dados["nomes"][:]
    nomes_ordenados.sort(key=str.lower)
    print("Ordem alfabética:", ", ".join(nomes_ordenados))
    listar_modalidades(dados)


def selecionar_bolsistas():
    nomes, horas = [], []
    while True:
        nomes.append(ler_texto("Nome: ", nome=True))
        horas.append(ler_int("Horas complementares: ", 0))
        # Aqui a regra é adicionar PRIMEIRO e validar diretamente nas listas.
        if horas[-1] < 400:
            nomes.pop()
            horas.pop()
            print("Candidato não atinge 400 horas.")
        if not confirmar():
            break
    if not nomes:
        print("Nenhum bolsista aprovado.")
        return
    for i in range(len(nomes)):
        print(nomes[i], "-", horas[i], "horas")
    print("Maior quantidade:", ", ".join(nomes[i] for i in maiores_indices(horas)))
    print("Total de horas:", sum(horas))
    escrever_linhas("bolsistas.txt", [f"{nomes[i]};{horas[i]}" for i in range(len(nomes))])


def menu_participantes(dados):
    if dados is None:
        print("Cadastro indisponível: não foi possível ler o arquivo.")
        return
    while True:
        titulo("PARTICIPANTES")
        print("[1] Cadastrar\n[2] Listar\n[3] Atualizar\n[4] Excluir"
              "\n[5] Consultar\n[6] Relatório\n[7] Bolsistas\n[0] Voltar")
        opcao = escolher("Opção: ", tuple("01234567"))
        if opcao == "0":
            return
        elif opcao == "1":
            while True:
                cadastrar_participante(dados)
                if not confirmar("Cadastrar outro? [S/N]: "):
                    break
        elif opcao == "2":
            listar_participantes(dados)
        elif opcao == "3":
            atualizar_participante(dados)
        elif opcao == "4":
            excluir_participante(dados)
        elif opcao == "5":
            consultar_participante(dados)
        elif opcao == "6":
            relatorio_participantes(dados)
        else:
            selecionar_bolsistas()


# ============================================================
# 3. ESTOQUE — DICIONÁRIOS E TUPLAS
# ============================================================

ARQ_ESTOQUE = "estoque.txt"


def carregar_estoque():
    estoque = {}
    linhas = ler_linhas(ARQ_ESTOQUE)
    if linhas is None:
        return None
    for linha in linhas:
        try:
            codigo, nome, quantidade, preco = linha.split(";")
            quantidade, preco = int(quantidade), float(preco)
            if (codigo in estoque or not codigo or not nome or quantidade < 0
                    or not 0 < preco < float("inf")):
                raise ValueError("registro inválido")
        except ValueError:
            print("Aviso: linha de estoque inválida ignorada.")
        else:
            estoque[codigo] = [nome, quantidade, preco]
    return estoque


def salvar_estoque(estoque):
    linhas = [f"{codigo};{nome};{quantidade};{preco}"
              for codigo, (nome, quantidade, preco) in estoque.items()]
    return escrever_linhas(ARQ_ESTOQUE, linhas)


def aplicar_estoque(estoque, copia):
    if salvar_estoque(copia):
        estoque.clear()
        estoque.update(copia)
        return True
    return False


def ler_produto():
    nome = ler_texto("Nome do produto: ")
    quantidade = ler_int("Quantidade: ", 0)
    preco = ler_float("Preço unitário: R$ ", positivo=True)
    return [nome, quantidade, preco]


def adicionar_produto(estoque):
    codigo = ler_texto("Código: ")
    if codigo in estoque:
        print("Código já cadastrado.")
        return False
    copia = estoque.copy()
    copia[codigo] = ler_produto()
    if aplicar_estoque(estoque, copia):
        print("Produto cadastrado.")
        return True
    return False


def consultar_codigo(estoque):
    codigo = ler_texto("Código do produto: ")
    try:
        produto = estoque[codigo]
    except KeyError:
        print("Código não encontrado.")
        return None
    else:
        print(f"{codigo} — {produto[0]} | {produto[1]} un. | {dinheiro(produto[2])}")
        return codigo


def listar_estoque(estoque):
    if not estoque:
        print("Estoque vazio.")
        return
    total = 0
    for codigo, produto in estoque.items():
        nome, quantidade, preco = produto
        valor = quantidade * preco
        total += valor
        print(f"{codigo:10} {nome:24} {quantidade:5} un. | {dinheiro(valor)}")
    quantidades = [produto[1] for produto in estoque.values()]
    print("Produtos diferentes:", len(estoque.keys()))
    print("Unidades:", sum(quantidades))
    print("Maior estoque:", ", ".join(p[0] for p in estoque.values() if p[1] == max(quantidades)))
    print("Menor estoque:", ", ".join(p[0] for p in estoque.values() if p[1] == min(quantidades)))
    print("Valor total:", dinheiro(total))


def registrar_venda_estoque(estoque):
    codigo = consultar_codigo(estoque)
    if codigo is None:
        return
    produto = estoque.get(codigo)
    quantidade = ler_int("Unidades vendidas: ", 1)
    if quantidade > produto[1]:
        print("Estoque insuficiente; venda cancelada.")
        return
    copia = estoque.copy()
    copia[codigo] = [produto[0], produto[1] - quantidade, produto[2]]
    valor = quantidade * produto[2]
    if aplicar_estoque(estoque, copia):
        registrar_receita("VENDA_ESTOQUE", valor, quantidade)
        print("Venda:", dinheiro(valor))


def inverter_dicionario(dicionario):
    novo = {}
    for chave, valor in dicionario.items():
        if valor in novo:
            raise ValueError("Valores precisam ser distintos.")
        novo[valor] = chave
    return novo


def demonstrar_setores():
    setores = {"01": "Logística", "02": "Robótica", "03": "Design"}
    print("Original:", setores)
    print("Invertido:", inverter_dicionario(setores))
    categorias = ("arduino", "mouse", "teclado", "monitor", "sensor")
    for i in range(len(categorias)):
        palavra = categorias[i]
        vogais = [letra for letra in palavra if letra in "aeiou"]
        print(i, palavra, "Vogais:", " ".join(vogais))


def menu_estoque(estoque):
    if estoque is None:
        print("Estoque indisponível: erro de leitura.")
        return
    while True:
        titulo("ESTOQUE")
        print("[1] Cadastrar produto\n[2] Consultar\n[3] Atualizar\n[4] Excluir"
              "\n[5] Listar\n[6] Vender\n[7] Cadastro em lote"
              "\n[8] Setores e tuplas\n[0] Voltar")
        opcao = escolher("Opção: ", tuple("012345678"))
        if opcao == "0":
            return
        elif opcao == "1":
            adicionar_produto(estoque)
        elif opcao == "2":
            consultar_codigo(estoque)
        elif opcao == "3":
            codigo = consultar_codigo(estoque)
            if codigo is not None:
                copia = estoque.copy()
                copia[codigo] = ler_produto()
                if aplicar_estoque(estoque, copia):
                    print("Produto atualizado.")
        elif opcao == "4":
            codigo = consultar_codigo(estoque)
            if codigo is not None and confirmar("Excluir? [S/N]: "):
                copia = estoque.copy()
                del copia[codigo]
                if aplicar_estoque(estoque, copia):
                    print("Produto excluído.")
        elif opcao == "5":
            listar_estoque(estoque)
        elif opcao == "6":
            registrar_venda_estoque(estoque)
        elif opcao == "7":
            n = ler_int("Quantos produtos válidos? ", 1)
            for i in range(n):
                print(f"Produto {i + 1}/{n}")
                while not adicionar_produto(estoque):
                    if not confirmar("Tentar novamente? [S/N]: "):
                        break
        else:
            demonstrar_setores()


# ============================================================
# 4. FINANCEIRO E LOGÍSTICA
# ============================================================

def registrar_receita(tipo, valor, quantidade=1):
    return escrever_linhas("financeiro.txt", [f"{tipo};{valor:.2f};{quantidade}"], "a")


def ler_receitas():
    registros = []
    linhas = ler_linhas("financeiro.txt")
    if linhas is None:
        return None
    for linha in linhas:
        try:
            tipo, valor, quantidade = linha.split(";")
            valor, quantidade = float(valor), int(quantidade)
            if not (0 <= valor < float("inf")) or quantidade < 0:
                raise ValueError
        except ValueError:
            print("Aviso: lançamento financeiro inválido ignorado.")
        else:
            registros.append((tipo, valor, quantidade))
    return registros


def valor_pagamento(valor, dias):
    return valor if dias == 0 else valor * (1 + 0.05 + 0.01 * dias)


def valor_pagamento_monitoria(valor, dias):
    return valor if dias == 0 else valor * (1 + 0.10 + 0.02 * dias)


def calcular_gorjeta(valor, percentual):
    return valor * percentual / 100


def calcular_desconto(quantidade, preco):
    total = quantidade * preco
    if quantidade >= 500:
        total *= 0.70
    return total


def vender_ingressos():
    precos = {1: 100, 2: 50, 3: 180}
    tipos = {1: "Inteira", 2: "Meia", 3: "VIP"}
    contagens = {1: 0, 2: 0, 3: 0}
    n = ler_int("Quantidade de ingressos: ", 1)
    total = 0
    for i in range(n):
        print(f"Ingresso {i + 1}")
        tipo = ler_int("[1] Inteira [2] Meia [3] VIP: ", 1, 3)
        valor = precos[tipo] * 1.10
        total += valor
        contagens[tipo] += 1
        print("Valor com taxa:", dinheiro(valor))
    for tipo, quantidade in contagens.items():
        print(tipos[tipo], ":", quantidade)
    print("Total:", dinheiro(total))
    registrar_receita("INGRESSO", total, n)


def registrar_25_vendas():
    # Contadores e acumuladores, sem usar listas.
    total, acima, ate = 0, 0, 0
    maior, menor = None, None
    for i in range(25):
        print(f"Venda {i + 1}/25")
        quantidade = ler_int("Quantidade: ", 1)
        preco = ler_float("Preço unitário: ", positivo=True)
        valor = calcular_desconto(quantidade, preco)
        total += valor
        if valor > 50:
            acima += 1
        else:
            ate += 1
        if maior is None or valor > maior:
            maior = valor
        if menor is None or valor < menor:
            menor = valor
        print(dinheiro(valor))
    print("Total:", dinheiro(total), "| Média:", dinheiro(total / 25))
    print("Maior:", dinheiro(maior), "| Menor:", dinheiro(menor))
    print("Acima de R$ 50:", acima, "| Até R$ 50:", ate)
    registrar_receita("LOTE_VENDAS", total, 25)


def cobrar_prestacoes():
    modalidade = escolher("[1] Multa 5% + 1%/dia [2] Multa 10% + 2%/dia: ", ("1", "2"))
    total, atrasados = 0, 0
    for i in range(5):
        print(f"Cliente {i + 1}")
        valor = ler_float("Prestação: ", positivo=True)
        dias = ler_int("Dias em atraso: ", 0)
        pago = (valor_pagamento(valor, dias) if modalidade == "1"
                else valor_pagamento_monitoria(valor, dias))
        total += pago
        if dias > 0:
            atrasados += 1
        print("Valor a pagar:", dinheiro(pago))
    print("Total recebido:", dinheiro(total), "| Em atraso:", atrasados)
    registrar_receita("PRESTACAO", total, 5)


def restaurante():
    conta = ler_float("Valor da conta: ", positivo=True)
    pessoas = ler_int("Número de pessoas: ", 1)
    percentual = ler_float("Percentual de gorjeta: ", 0)
    gorjeta = calcular_gorjeta(conta, percentual)
    total = conta + gorjeta
    print("Gorjeta:", dinheiro(gorjeta))
    print("Conta total:", dinheiro(total))
    print("Por pessoa:", dinheiro(total / pessoas))
    registrar_receita("RESTAURANTE", total)


def fluxo_caixa():
    contador = 0
    total = 0
    maior = menor = None
    while True:
        valor = ler_float("Entrada financeira (0 encerra): ", 0)
        if valor == 0:
            break
        contador += 1
        total += valor
        if maior is None or valor > maior:
            maior = valor
        if menor is None or valor < menor:
            menor = valor
    if contador == 0:
        print("Nenhuma entrada registrada.")
        return
    print("Entradas:", contador, "| Total bruto:", dinheiro(total))
    print("Média:", dinheiro(total / contador))
    print("Maior:", dinheiro(maior), "| Menor:", dinheiro(menor))
    liquido = total * 0.90 if total > 1000 else total
    print("Total após desconto:", dinheiro(liquido))
    registrar_receita("FLUXO_CAIXA", liquido, contador)


def cedulas(valor):
    resultado = {}
    for nota in (100, 50, 20, 10, 5, 2, 1):
        quantidade = valor // nota
        valor %= nota
        if quantidade > 0:
            resultado[nota] = quantidade
    return resultado


def caixa_eletronico():
    valor = ler_int("Valor inteiro do saque: ", 1)
    resposta = cedulas(valor)
    for nota, quantidade in resposta.items():
        print(f"{quantidade} cédula(s) de {nota}")
    print("Total de cédulas:", sum(resposta.values()))


def calcular_frete(gramas):
    return 12 + 0.03 * gramas


def calcular_estacionamento(horas):
    return 14 if horas <= 4 else 14 + 2 * (horas - 4)


def calcular_transporte(distancia, minutos):
    return distancia * 2.50 + minutos * 0.30


def calcular_viagem(distancia, velocidade, consumo, preco):
    tempo = distancia / velocidade
    litros = distancia / consumo
    return tempo, litros, litros * preco


def depreciacao(valor, taxa):
    primeiro = valor * (1 - taxa / 100)
    segundo = primeiro * (1 - taxa / 100)
    return primeiro, segundo


def conta_energia(consumo, bandeira):
    tarifa = {"V": 0.65, "A": 0.67, "R": 0.70}[bandeira]
    total = consumo * tarifa
    return total * 1.03 if consumo > 500 else total


def menu_logistica():
    while True:
        titulo("SERVIÇOS LOGÍSTICOS")
        print("[1] Frete\n[2] Estacionamento\n[3] Transporte\n[4] Viagem"
              "\n[5] Depreciação\n[6] Energia\n[7] Frete regional\n[0] Voltar")
        opcao = escolher("Opção: ", tuple("01234567"))
        if opcao == "0":
            return
        elif opcao == "1":
            peso = ler_float("Peso em gramas: ", positivo=True)
            total = calcular_frete(peso)
            print("Frete:", dinheiro(total), f"| Custo por grama: R$ {total / peso:.3f}")
        elif opcao == "2":
            horas = ler_float("Horas: ", positivo=True)
            print("Estacionamento:", dinheiro(calcular_estacionamento(horas)))
        elif opcao == "3":
            km = ler_float("Distância em km: ", 0)
            minutos = ler_float("Minutos: ", 0)
            print("Corrida:", dinheiro(calcular_transporte(km, minutos)))
        elif opcao == "4":
            km = ler_float("Distância em km: ", 0)
            velocidade = ler_float("Velocidade média km/h: ", positivo=True)
            consumo = ler_float("Consumo km/l: ", positivo=True)
            preco = ler_float("Preço do litro: ", positivo=True)
            tempo, litros, custo = calcular_viagem(km, velocidade, consumo, preco)
            print(f"Tempo: {tempo:.2f}h | Litros: {litros:.2f} | Custo: {dinheiro(custo)}")
        elif opcao == "5":
            valor = ler_float("Valor original: ", positivo=True)
            taxa = ler_float("Depreciação anual (%): ", 0, 100)
            primeiro, segundo = depreciacao(valor, taxa)
            print("Original:", dinheiro(valor))
            print("Ano 1:", dinheiro(primeiro), "| Ano 2:", dinheiro(segundo))
        elif opcao == "6":
            consumo = ler_float("Consumo em kWh: ", 0)
            bandeira = escolher("[V] Verde [A] Amarela [R] Vermelha: ", ("V", "A", "R"))
            print("Energia:", dinheiro(conta_energia(consumo, bandeira)))
        else:
            peso = ler_float("Peso em kg: ", positivo=True)
            distancia = ler_float("Distância em km: ", 0)
            regiao = escolher("[NE] Nordeste [N] Norte [S] Sul [SE] Sudeste [CO] Centro-Oeste: ",
                              ("NE", "N", "S", "SE", "CO"))
            if regiao == "NE":
                total = 5 + max(0, peso - 10) * 0.50
            elif regiao == "N":
                total = 12 + max(0, peso - 10) * 1.00
            else:
                total = 8 + max(0, distancia - 500) * 0.05
            print("Frete regional:", dinheiro(total))


def menu_financeiro():
    while True:
        titulo("FINANCEIRO")
        print("[1] Ingressos\n[2] 25 vendas\n[3] Prestações\n[4] Restaurante"
              "\n[5] Fluxo de caixa\n[6] Caixa eletrônico\n[7] Logística\n[8] Lançamentos\n[0] Voltar")
        opcao = escolher("Opção: ", tuple("012345678"))
        if opcao == "0":
            return
        elif opcao == "1":
            vender_ingressos()
        elif opcao == "2":
            registrar_25_vendas()
        elif opcao == "3":
            cobrar_prestacoes()
        elif opcao == "4":
            restaurante()
        elif opcao == "5":
            fluxo_caixa()
        elif opcao == "6":
            caixa_eletronico()
        elif opcao == "7":
            menu_logistica()
        else:
            mostrar_arquivo("financeiro.txt")


# ============================================================
# 5. AVALIAÇÕES — MATRIZES
# ============================================================

PROJETOS = ("SentinelaLog", "O Som que se Sente", "Biblioteca Central", "A Última Roda")
CRITERIOS = ("Criatividade", "Programação", "Design", "Apresentação")


def preencher_matriz(n, real=True):
    matriz = []
    for linha in range(n):
        nova_linha = []
        for coluna in range(n):
            mensagem = f"Valor [{linha}][{coluna}]: "
            if real:
                nova_linha.append(ler_float(mensagem, 0, 10))
            else:
                nova_linha.append(ler_int(mensagem, 0))
        matriz.append(nova_linha)
    return matriz


def exibir_matriz(matriz):
    if not matriz:
        print("Matriz ainda não preenchida.")
        return
    for linha in range(len(matriz)):
        for coluna in range(len(matriz[linha])):
            print(f"{matriz[linha][coluna]:9.2f}", end=" ")
        print()


def salvar_matriz(caminho, matriz):
    return escrever_linhas(caminho, [";".join(str(x) for x in linha) for linha in matriz])


def carregar_matriz(caminho, n, real):
    linhas = ler_linhas(caminho)
    if not linhas:
        return []
    try:
        conversor = float if real else int
        matriz = [[conversor(valor) for valor in linha.split(";")] for linha in linhas]
        if len(matriz) != n or any(len(linha) != n for linha in matriz):
            raise ValueError
        for linha in matriz:
            for valor in linha:
                if not 0 <= valor < float("inf") or (real and valor > 10):
                    raise ValueError
    except ValueError:
        print("Matriz persistida inválida.")
        return []
    return matriz


def operar_matriz(matriz, eixo, indice, operacao):
    if not 0 <= indice < len(matriz):
        raise IndexError("Índice inválido.")
    if eixo not in ("L", "C"):
        raise ValueError("Eixo inválido.")
    total, produto, aprovados = 0, 1, 0
    menor = maior = matriz[indice][0] if eixo == "L" else matriz[0][indice]
    for i in range(len(matriz)):
        valor = matriz[indice][i] if eixo == "L" else matriz[i][indice]
        total += valor
        produto *= valor
        if valor >= 7:
            aprovados += 1
        if valor < menor:
            menor = valor
        if valor > maior:
            maior = valor
    if operacao == "S":
        return total
    elif operacao == "M":
        return total / len(matriz)
    elif operacao == "X":
        return maior
    elif operacao == "N":
        return menor
    elif operacao == "P":
        return produto
    elif operacao == "A":
        return aprovados
    raise ValueError("Operação inválida.")


def operacao_interativa(matriz):
    exibir_matriz(matriz)
    eixo = escolher("[L] Linha ou [C] Coluna: ", ("L", "C"))
    indice = ler_int("Índice: ", 0, len(matriz) - 1)
    operacao = escolher("[S] Soma [M] Média [X] Máximo [N] Mínimo [P] Produto [A] Aprovações: ",
                        ("S", "M", "X", "N", "P", "A"))
    valores = []
    for i in range(len(matriz)):
        valores.append(matriz[indice][i] if eixo == "L" else matriz[i][indice])
    print("Valores analisados:", valores)
    print(f"Resultado: {operar_matriz(matriz, eixo, indice, operacao):.2f}")


def medias_projetos(matriz):
    return [operar_matriz(matriz, "C", i, "M") for i in range(len(matriz))]


def relatorio_matriz(matriz):
    exibir_matriz(matriz)
    n = len(matriz)
    total, diagonal, produto, secundaria = 0, 0, 1, 0
    for linha in range(n):
        for coluna in range(n):
            total += matriz[linha][coluna]
            if linha == coluna:
                diagonal += matriz[linha][coluna]
                produto *= matriz[linha][coluna]
            if linha + coluna == n - 1:
                secundaria += matriz[linha][coluna]
    media_geral_matriz = total / (n * n)
    print(f"Média geral: {media_geral_matriz:.2f}")
    print(f"Soma diagonal principal: {diagonal:.2f}")
    print(f"Produto diagonal principal: {produto:.2f}")
    print(f"Soma diagonal secundária: {secundaria:.2f}")
    print("Valores menores ou iguais à média:")
    for l in range(n):
        for c in range(n):
            if matriz[l][c] <= media_geral_matriz:
                print(f"[{l}][{c}] = {matriz[l][c]}")
    medias = medias_projetos(matriz)
    for i in range(n):
        print(f"{PROJETOS[i]}: {medias[i]:.2f}")
    print("Melhor(es):", ", ".join(PROJETOS[i] for i in maiores_indices(medias)))


def relatorio_producao(matriz):
    exibir_matriz(matriz)
    a = operar_matriz(matriz, "C", 0, "S")
    b = operar_matriz(matriz, "L", 1, "S")
    c = 0
    impares = 0
    for l in range(3):
        c += matriz[l][l]
        for coluna in range(3):
            if matriz[l][coluna] % 2 != 0:
                impares += matriz[l][coluna]
    resultados = [a, b, c]
    auditores = ("A", "B", "C")
    for i in range(3):
        print(f"Auditor {auditores[i]} = {resultados[i]}")
    print("Maior soma (empates incluídos):",
          ", ".join(auditores[i] for i in maiores_indices(resultados)))
    print("Soma dos ímpares:", impares)
    print("Menor da terceira linha:", operar_matriz(matriz, "L", 2, "N"))
    print("Maior da segunda coluna:", operar_matriz(matriz, "C", 1, "X"))
    coluna = ler_int("Coluna para produto: ", 0, 2)
    print("Produto:", operar_matriz(matriz, "C", coluna, "P"))


def menu_avaliacoes():
    matriz = carregar_matriz("avaliacoes.txt", 4, True)
    producao = carregar_matriz("producao.txt", 3, False)
    while True:
        titulo("AVALIAÇÕES")
        print("[1] Preencher matriz 4x4\n[2] Operações\n[3] Relatório 4x4"
              "\n[4] Preencher matriz 3x3\n[5] Relatório 3x3\n[0] Voltar")
        opcao = escolher("Opção: ", tuple("012345"))
        if opcao == "0":
            return
        elif opcao == "1":
            for i in range(4):
                print(f"Linha {i}: {CRITERIOS[i]} | Coluna {i}: {PROJETOS[i]}")
            nova = preencher_matriz(4)
            if salvar_matriz("avaliacoes.txt", nova):
                matriz = nova
            exibir_matriz(nova)
        elif opcao == "2" or opcao == "3":
            if not matriz:
                print("Preencha primeiro a matriz 4x4.")
            elif opcao == "2":
                operacao_interativa(matriz)
            else:
                relatorio_matriz(matriz)
        elif opcao == "4":
            nova = preencher_matriz(3, False)
            if salvar_matriz("producao.txt", nova):
                producao = nova
            exibir_matriz(nova)
        elif not producao:
            print("Preencha primeiro a matriz 3x3.")
        else:
            relatorio_producao(producao)


# ============================================================
# 6. STRINGS
# ============================================================

VOGAIS = "aeiouáéíóúâêôãõàü"


def contar_vogais(texto):
    contador = 0
    for letra in texto.lower():
        if letra in VOGAIS:
            contador += 1
    return contador


def contar_consoantes(texto):
    return sum(1 for letra in texto.lower() if letra.isalpha() and letra not in VOGAIS)


def contar_palavras(texto):
    return len(texto.split())


def contar_espacos(texto):
    return texto.count(" ")


def contar_caractere(texto, alvo):
    contador = 0
    for letra in texto:
        if letra == alvo:
            contador += 1
    return contador


def eh_palindromo(texto):
    limpo = "".join(texto.lower().split())
    return bool(limpo) and limpo == limpo[::-1]


def substituir_espacos(texto, caractere):
    resultado = ""
    for letra in texto:
        if letra == " ":
            resultado += caractere
        else:
            resultado += letra
    return resultado


def gerar_cracha(nome):
    nome = nome.strip()
    if not nome:
        return ("", 0, "", "")
    return nome.upper(), len(nome), nome[0].upper(), nome[-1].upper()


def classificar_comentario(texto):
    return ("Comentário rico em vogais" if contar_vogais(texto) >= 5
            else "Comentário simples")


def relatorio_textual():
    texto = ler_texto("Informe uma frase: ")
    alvo = ler_texto("Caractere a localizar: ")
    while len(alvo) != 1:
        alvo = ler_texto("Informe somente um caractere: ")
    print("Original:", texto)
    print("Maiúsculas:", texto.upper())
    print("Minúsculas:", texto.lower())
    print("Invertido:", texto[::-1])
    print("Primeira e última letra:", texto[0], texto[-1])
    print("Caracteres com espaços:", len(texto))
    print("Caracteres sem espaços:", len("".join(texto.split())))
    print("Palavras:", contar_palavras(texto))
    print("Vogais:", contar_vogais(texto), "| Consoantes:", contar_consoantes(texto))
    print("Espaços:", contar_espacos(texto))
    print(f"Ocorrências de '{alvo}':", contar_caractere(texto, alvo))
    print("Palíndromo:", "Sim" if eh_palindromo(texto) else "Não")
    print(classificar_comentario(texto))
    escrever_linhas("analise_textual.txt", [f"Palavras: {contar_palavras(texto)}",
                                            f"Vogais: {contar_vogais(texto)}",
                                            f"Consoantes: {contar_consoantes(texto)}"])


def menu_textos():
    while True:
        titulo("ANALISADOR DE TEXTOS")
        print("[1] Relatório\n[2] Substituir palavra\n[3] Escada\n[4] Crachá"
              "\n[5] Substituir espaços\n[0] Voltar")
        opcao = escolher("Opção: ", tuple("012345"))
        if opcao == "0":
            return
        elif opcao == "1":
            relatorio_textual()
        elif opcao == "2":
            frase = ler_texto("Frase: ")
            antiga = ler_texto("Palavra original: ")
            if antiga not in frase.split():
                print("A palavra fornecida não está na frase.")
            else:
                nova = ler_texto("Nova palavra: ")
                # Substitui tokens completos, sem modificar trechos de outras palavras.
                palavras = [palavra.replace(antiga, nova) if palavra == antiga else palavra
                            for palavra in frase.split()]
                print(" ".join(palavras).upper())
        elif opcao == "3":
            nome = ler_texto("Nome: ", nome=True).upper()
            for i in range(1, len(nome) + 1):
                print(nome[:i])
        elif opcao == "4":
            nome = ler_texto("Nome: ", nome=True)
            formatado, tamanho, primeira, ultima = gerar_cracha(nome)
            print(f"{formatado} | {tamanho} caracteres | {primeira} - {ultima}")
        else:
            frase = ler_texto("Frase: ")
            caractere = ler_texto("Caractere substituto: ")
            while len(caractere) != 1:
                caractere = ler_texto("Digite um único caractere: ")
            print(substituir_espacos(frase, caractere))


# ============================================================
# 7. NÚMEROS E FUNÇÕES
# ============================================================

def verificar_paridade(numero):
    return "par" if numero % 2 == 0 else "ímpar"


def verificar_primo(numero):
    if numero < 2:
        return False
    divisor = 2
    while divisor * divisor <= numero:
        if numero % divisor == 0:
            return False
        divisor += 1
    return True


def eh_perfeito(numero):
    if numero <= 1:
        return False
    soma = 0
    for divisor in range(1, numero):
        if numero % divisor == 0:
            soma += divisor
    return soma == numero


def filtrar_pares(lista):
    return [numero for numero in lista if numero % 2 == 0]


def filtrar_intervalo(lista, minimo, maximo):
    return [numero for numero in lista if minimo <= numero <= maximo]


def inverter_lista(lista):
    nova = []
    for i in range(len(lista) - 1, -1, -1):
        nova.append(lista[i])
    return nova


def remover_duplicados(lista):
    nova = []
    for elemento in lista:
        if elemento not in nova:
            nova.append(elemento)
    return nova


def buscar_indices(lista, alvo):
    indices = []
    for i in range(len(lista)):
        if lista[i] == alvo:
            indices.append(i)
    return indices


def separar_sinais(lista):
    positivos, negativos = [], []
    for numero in lista:
        if numero >= 0:
            positivos.append(numero)
        else:
            negativos.append(numero)
    return positivos, negativos


def soma_acumulada(lista):
    nova, total = [], 0
    for numero in lista:
        total += numero
        nova.append(total)
    return nova


def media_geral(lista):
    if not lista or not any(numero > 0 for numero in lista):
        return 0.0
    return sum(abs(numero) for numero in lista) / len(lista)


def somar(a, b):
    return a + b


def subtrair(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    return max(a, b) / min(a, b)


def raiz_quadrada(numero):
    if numero < 0:
        raise ValueError("Não há raiz real de número negativo.")
    return numero ** 0.5


def classificar_nota(nota):
    if not 0 <= nota <= 10:
        raise ValueError("Nota deve estar entre 0 e 10.")
    if nota >= 9:
        return "Excelente"
    elif nota >= 7:
        return "Aprovado"
    elif nota >= 5:
        return "Recuperação"
    return "Reprovado"


def analisar_numeros_continuamente():
    quantidade = pares = impares = primos = perfeitos = total = 0
    maior = menor = None
    while True:
        numero = ler_int("Inteiro positivo (0 encerra): ", 0)
        if numero == 0:
            break
        quantidade += 1
        total += numero
        paridade = verificar_paridade(numero)
        if paridade == "par":
            pares += 1
        else:
            impares += 1
        primo = verificar_primo(numero)
        perfeito = eh_perfeito(numero)
        if primo:
            primos += 1
        if perfeito:
            perfeitos += 1
        if maior is None or numero > maior:
            maior = numero
        if menor is None or numero < menor:
            menor = numero
        print(f"{numero} é {paridade}; primo: {primo}; perfeito: {perfeito}.")
        print("Divisores:", end=" ")
        for divisor in range(1, numero + 1):
            if numero % divisor == 0:
                print(divisor, end=" ")
        print()
    if quantidade == 0:
        print("Nenhum número informado.")
        return
    resumo = [f"Quantidade: {quantidade}", f"Pares: {pares}", f"Ímpares: {impares}",
              f"Primos: {primos}", f"Perfeitos: {perfeitos}", f"Maior: {maior}",
              f"Menor: {menor}", f"Média: {total / quantidade:.2f}"]
    for linha in resumo:
        print(linha)
    escrever_linhas("analise_numerica.txt", resumo)


def analisar_lista():
    lista = []
    for i in range(10):
        lista.append(ler_int(f"Número {i + 1}: "))
    minimo = ler_int("Limite inferior: ")
    maximo = ler_int("Limite superior: ", minimo)
    alvo = ler_int("Valor a localizar: ")
    print("Original:", lista)
    print("Pares:", filtrar_pares(lista))
    print("Intervalo:", filtrar_intervalo(lista, minimo, maximo))
    print("Extremos:", extremos(lista))
    print("Invertida:", inverter_lista(lista))
    print("Sem duplicatas:", remover_duplicados(lista))
    print("Índices:", buscar_indices(lista, alvo))
    print("Separação por sinal:", separar_sinais(lista))
    print("Soma acumulada:", soma_acumulada(lista))
    print("Média absoluta:", media_geral(lista))


def calculadora():
    while True:
        print("[+] Soma [-] Subtração [*] Multiplicação [/] Divisão [R] Raiz [0] Voltar")
        operacao = escolher("Operação: ", ("+", "-", "*", "/", "R", "0"))
        if operacao == "0":
            return
        a = ler_float("Primeiro valor: ")
        try:
            if operacao == "R":
                resultado = raiz_quadrada(a)
            else:
                b = ler_float("Segundo valor: ")
                if operacao == "+":
                    resultado = somar(a, b)
                elif operacao == "-":
                    resultado = subtrair(a, b)
                elif operacao == "*":
                    resultado = multiplicar(a, b)
                else:
                    resultado = dividir(a, b)
        except ZeroDivisionError:
            print("Não é possível dividir por zero.")
        except ValueError as erro:
            print(erro)
        else:
            print(f"Resultado: {resultado:.4f}")


def menu_numeros(dados):
    while True:
        titulo("ANALISADOR DE NÚMEROS")
        print("[1] Análise contínua\n[2] Lista de dez números\n[3] Calculadora"
              "\n[4] Classificar notas\n[5] Quadrados\n[6] Perfeitos até N\n[0] Voltar")
        opcao = escolher("Opção: ", tuple("0123456"))
        if opcao == "0":
            return
        elif opcao == "1":
            analisar_numeros_continuamente()
        elif opcao == "2":
            analisar_lista()
        elif opcao == "3":
            calculadora()
        elif opcao == "4":
            if dados and dados["notas"]:
                aprovados = 0
                for i in range(len(dados["notas"])):
                    nota = dados["notas"][i]
                    print(dados["nomes"][i], nota, classificar_nota(nota))
                    if nota >= 7:
                        aprovados += 1
                print("Aprovados:", aprovados)
            else:
                print("Sem notas cadastradas. Testando com quatro notas avulsas.")
                aprovados = 0
                for i in range(4):
                    nota = ler_float(f"Nota {i + 1}: ", 0, 10)
                    print(classificar_nota(nota))
                    if nota >= 7:
                        aprovados += 1
                print("Aprovados:", aprovados)
        elif opcao == "5":
            n = ler_int("N: ", 0)
            quadrados = {}
            for numero in range(n + 1):
                quadrados[numero] = numero ** 2
            print(quadrados)
        else:
            n = ler_int("N: ", 1)
            for numero in range(1, n + 1):
                total = 0
                for divisor in range(1, numero):
                    if numero % divisor == 0:
                        total += divisor
                if total == numero:
                    print(numero, "é perfeito!")


# ============================================================
# 8. VOTAÇÃO
# ============================================================

ARQ_VOTOS = "votos.txt"


def menu_candidatos():
    for i in range(len(PROJETOS)):
        print(f"[{i + 1}] {PROJETOS[i]}")
    print("[5] Branco | outros códigos = nulo")


def registrar_votos(fixo=True):
    menu_candidatos()
    votos = []
    if fixo:
        for i in range(10):
            # Guarda as entradas como texto, inclusive códigos nulos.
            voto = input(f"Voto {i + 1}: ").strip()
            votos.append(voto)
    else:
        while True:
            voto = input("Voto (0 encerra): ").strip()
            if voto == "0":
                break
            votos.append(voto)
    if escrever_linhas(ARQ_VOTOS, votos):
        print(f"Votação registrada: {len(votos)} voto(s).")
        apurar_votos()


def calcular_votos(linhas):
    contagens = [0, 0, 0, 0]
    brancos = nulos = 0
    for linha in linhas:
        voto = linha.strip()
        if voto in ("1", "2", "3", "4"):
            contagens[int(voto) - 1] += 1
        elif voto == "5":
            brancos += 1
        else:
            nulos += 1
    return contagens, brancos, nulos


def apurar_votos(exibir=True):
    linhas = ler_linhas(ARQ_VOTOS)
    if linhas is None:
        return None
    contagens, brancos, nulos = calcular_votos(linhas)
    validos = sum(contagens)
    if exibir:
        print("Total:", len(linhas), "| Válidos:", validos)
        for i in range(4):
            percentual = contagens[i] * 100 / validos if validos else 0
            print(f"{PROJETOS[i]}: {contagens[i]} voto(s) — {percentual:.2f}%")
        print("Brancos:", brancos, "| Nulos:", nulos)
        if validos:
            maiores = maiores_indices(contagens)
            menores = [i for i in range(4) if contagens[i] == min(contagens)]
            print("Mais votado(s):", ", ".join(PROJETOS[i] for i in maiores))
            print("Menos votado(s):", ", ".join(PROJETOS[i] for i in menores))
        else:
            print("Sem votos válidos; não há vencedor.")
    return (contagens, brancos, nulos)


def menu_votacao():
    while True:
        titulo("VOTAÇÃO")
        print("[1] Nova votação: 10 votos\n[2] Nova votação: quantidade indefinida"
              "\n[3] Apurar arquivo existente\n[0] Voltar")
        opcao = escolher("Opção: ", tuple("0123"))
        if opcao == "0":
            return
        elif opcao == "3":
            apurar_votos()
        elif confirmar("A nova votação substituirá a anterior. Continuar? [S/N]: "):
            registrar_votos(opcao == "1")


# ============================================================
# 9. MANIPULAÇÃO DE ARQUIVOS
# ============================================================

def detectar_repetidos():
    nomes = []
    while True:
        nome = ler_texto("Nome (SAIR encerra): ", nome=True)
        if nome.upper() == "SAIR":
            break
        nomes.append(nome)
    if not escrever_linhas("nomes.txt", nomes):
        return
    # Nova abertura, desta vez para leitura.
    linhas = ler_linhas("nomes.txt")
    if linhas is None:
        return
    contagens = {}
    grafias = {}
    for linha in linhas:
        chave = linha.strip().lower()
        if chave:
            contagens[chave] = contagens.get(chave, 0) + 1
            if chave not in grafias:
                grafias[chave] = linha.strip()
    repetidos = False
    for chave, quantidade in contagens.items():
        if quantidade > 1:
            print(f"{grafias[chave]}: {quantidade} ocorrências")
            repetidos = True
    if not repetidos:
        print("Nenhum nome repetido.")


def menu_recordes():
    while True:
        titulo("RECORDES")
        opcao = escolher("[1] Ler [2] Adicionar [0] Voltar: ", ("1", "2", "0"))
        if opcao == "0":
            return
        elif opcao == "1":
            mostrar_arquivo("recordes.txt")
        else:
            linhas = ler_linhas("recordes.txt")
            if linhas is None:
                continue
            try:
                valores = [float(linha) for linha in linhas if linha.strip()]
                if any(not 0 <= valor < float("inf") for valor in valores):
                    raise ValueError
            except ValueError:
                print("Arquivo contém pontuação inválida; não será alterado.")
                continue
            pontuacao = ler_float("Nova pontuação: ", 0)
            if valores and pontuacao <= max(valores):
                print("Não superou o recorde.")
            elif escrever_linhas("recordes.txt", [str(pontuacao)], "a"):
                print("Novo recorde!")


def exportar_participantes(dados):
    linhas = [str(len(dados["nomes"]))]
    for i in range(len(dados["nomes"])):
        linhas.append(f"{dados['nomes'][i]};{dados['idades'][i]}")
    if escrever_linhas("exportacao.txt", linhas):
        try:
            with open("exportacao.txt", "r", encoding="utf-8") as arquivo:
                print("Quantidade informada:", arquivo.readline().strip())
                for linha in arquivo:
                    print(linha.strip())
        except (OSError, UnicodeError) as erro:
            print("Erro ao ler exportação:", erro)


def menu_arquivos(dados):
    while True:
        titulo("ARQUIVOS")
        print("[1] Cadastrar participante\n[2] Ler participantes\n[3] Consultar"
              "\n[4] Atualizar\n[5] Excluir\n[6] Agrupar por modalidade"
              "\n[7] Nomes repetidos\n[8] Recordes\n[9] Exportar\n[0] Voltar")
        opcao = escolher("Opção: ", tuple("0123456789"))
        if opcao == "0":
            return
        if dados is None and opcao not in ("7", "8"):
            print("Arquivo de participantes indisponível.")
            continue
        if opcao == "1":
            cadastrar_participante(dados)
        elif opcao == "2":
            mostrar_arquivo(ARQ_PARTICIPANTES)
        elif opcao == "3":
            consultar_participante(dados)
        elif opcao == "4":
            atualizar_participante(dados)
        elif opcao == "5":
            excluir_participante(dados)
        elif opcao == "6":
            listar_modalidades(dados)
        elif opcao == "7":
            detectar_repetidos()
        elif opcao == "8":
            menu_recordes()
        else:
            exportar_participantes(dados)


# ============================================================
# 10. RELATÓRIO GERAL E BÔNUS DE SEGURANÇA
# ============================================================

def construir_relatorio(dados, estoque):
    linhas = ["=" * 58, "MOSTRA TECH — RELATÓRIO FINAL", "=" * 58,
              "", "PARTICIPANTES"]
    if dados is None:
        linhas.append("Dados indisponíveis: erro de leitura.")
    elif dados["nomes"]:
        linhas += [f"Aprovados atualmente: {len(dados['nomes'])}",
                   f"Média das notas: {media(dados['notas']):.2f}"]
    else:
        linhas.append("Nenhum dado registrado.")
    recusas = ler_linhas("recusas.txt")
    if recusas is not None:
        linhas.append(f"Recusas registradas: {len(recusas)}")
        if dados is not None:
            linhas.append(f"Total atual de aprovados + recusas registradas: {len(dados['nomes']) + len(recusas)}")
    linhas += ["", "ESTOQUE"]
    if estoque is None:
        linhas.append("Dados indisponíveis: erro de leitura.")
    elif estoque:
        linhas += [f"Produtos: {len(estoque)}",
                   f"Unidades: {sum(produto[1] for produto in estoque.values())}",
                   "Valor do estoque: " + dinheiro(sum(p[1] * p[2] for p in estoque.values()))]
    else:
        linhas.append("Nenhum dado registrado.")
    linhas += ["", "FINANCEIRO"]
    receitas = ler_receitas()
    if receitas is None:
        linhas.append("Dados indisponíveis: erro de leitura.")
    elif receitas:
        ingressos = sum(r[2] for r in receitas if r[0] == "INGRESSO")
        linhas += [f"Ingressos vendidos: {ingressos}",
                   f"Total arrecadado: {dinheiro(sum(r[1] for r in receitas))}"]
        tipos = {}
        for tipo, valor, quantidade in receitas:
            tipos[tipo] = tipos.get(tipo, 0) + valor
        for tipo, valor in tipos.items():
            linhas.append(f"{tipo}: {dinheiro(valor)}")
    else:
        linhas.append("Nenhum dado registrado.")
    linhas += ["", "PROJETOS"]
    matriz = carregar_matriz("avaliacoes.txt", 4, True)
    if matriz:
        medias = medias_projetos(matriz)
        linhas.append("Melhor(es): " + ", ".join(PROJETOS[i] for i in maiores_indices(medias)))
        linhas.append(f"Nota média vencedora: {max(medias):.2f}")
    else:
        linhas.append("Nenhum dado registrado.")
    linhas += ["", "VOTAÇÃO"]
    apuracao = apurar_votos(False)
    if apuracao is None:
        linhas.append("Dados indisponíveis: erro de leitura.")
    else:
        contagens, brancos, nulos = apuracao
        validos = sum(contagens)
        if validos + brancos + nulos == 0:
            linhas.append("Nenhum dado registrado.")
        else:
            vencedor = (", ".join(PROJETOS[i] for i in maiores_indices(contagens))
                        if validos else "Sem votos válidos")
            linhas += ["Vencedor(es): " + vencedor, f"Votos válidos: {validos}",
                       f"Votos brancos: {brancos}", f"Votos nulos: {nulos}"]
    for rotulo, arquivo in (("ANÁLISE NUMÉRICA", "analise_numerica.txt"),
                            ("ANÁLISE TEXTUAL", "analise_textual.txt")):
        linhas += ["", rotulo]
        conteudo = ler_linhas(arquivo)
        if conteudo is None:
            linhas.append("Dados indisponíveis: erro de leitura.")
        else:
            linhas += conteudo if conteudo else ["Nenhum dado registrado."]
    linhas.append("=" * 58)
    return linhas


def relatorio_geral(dados, estoque):
    linhas = construir_relatorio(dados, estoque)
    for linha in linhas:
        print(linha)
    if escrever_linhas("relatorio_final.txt", linhas):
        print("Relatório salvo em relatorio_final.txt.")


def dados_anonimos(dados, estoque):
    # Lista de campos permitidos construída a partir de agregados locais.
    # Não inclui nome, matrícula, observação livre, senha ou registro individual.
    if dados is None or estoque is None:
        return None
    return {"total_participantes": len(dados["nomes"]),
            "media_notas": round(media(dados["notas"]), 2) if dados["notas"] else None,
            "tipos_de_produtos": len(estoque),
            "unidades": sum(p[1] for p in estoque.values())}


def consulta_simulada(dados, estoque):
    titulo("BÔNUS — CONSULTA SIMULADA")
    resumo = dados_anonimos(dados, estoque)
    if resumo is None or (not resumo["total_participantes"] and not resumo["tipos_de_produtos"]):
        print("Não há dados suficientes para a consulta.")
        return
    print("Somente estes dados agregados seriam compartilhados:", resumo)
    print("Não há integração real, rede, chave de API ou execução de instruções externas.")
    if not confirmar("Autoriza o uso desses dados na simulação? [S/N]: "):
        print("Consulta cancelada.")
        return
    # Escolha fechada evita entrada livre de dados identificáveis ou instruções.
    pergunta = escolher("[1] Total de participantes [2] Média de notas [3] Unidades: ", ("1", "2", "3"))
    chaves = {"1": "total_participantes", "2": "media_notas", "3": "unidades"}
    chave = chaves[pergunta]
    # Sem bibliotecas e sem relógio: data/hora informada manualmente para o exercício.
    quando = ler_texto("Data e hora para o log (ex.: 21/12/2026 18:30): ")
    if escrever_linhas("consultas.log", [f"{quando};CONSULTA_SIMULADA;{chave}"], "a"):
        print("Resposta simulada:", resumo[chave])
    # Em integração real, manter chaves fora do código (.env e .gitignore),
    # nunca registrar segredos no log e jamais transformar respostas em comandos.
    # Não há eval(), exec(), execução de shell ou alteração automática de registros.


def main():
    if not autenticar():
        return
    dados = carregar_participantes()
    estoque = carregar_estoque()
    while True:
        titulo("MOSTRA TECH SYSTEM")
        print("[1] Controle de acesso e equipamentos\n[2] Participantes"
              "\n[3] Estoque\n[4] Financeiro e logística\n[5] Avaliação de projetos"
              "\n[6] Analisador de textos\n[7] Analisador de números\n[8] Votação"
              "\n[9] Arquivos\n[10] Relatório geral\n[11] Bônus de segurança\n[0] Sair")
        opcao = escolher("Digite a opção desejada: ", tuple(str(i) for i in range(12)))
        if opcao == "0":
            print("Sistema encerrado com segurança.")
            return
        elif opcao == "1":
            controle_equipamentos()
        elif opcao == "2":
            menu_participantes(dados)
        elif opcao == "3":
            menu_estoque(estoque)
        elif opcao == "4":
            menu_financeiro()
        elif opcao == "5":
            menu_avaliacoes()
        elif opcao == "6":
            menu_textos()
        elif opcao == "7":
            menu_numeros(dados)
        elif opcao == "8":
            menu_votacao()
        elif opcao == "9":
            menu_arquivos(dados)
        elif opcao == "10":
            relatorio_geral(dados, estoque)
        else:
            consulta_simulada(dados, estoque)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nEntrada encerrada. Os registros já salvos foram mantidos.")
