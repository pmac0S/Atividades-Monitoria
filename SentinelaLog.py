# SentinelaLog — versão unificada
# CESAR School | Fundamentos de Programação | 2026.2
# Reúne os 11 módulos originais sem alterar a lógica das funções.
# Execute com Python 3.12 ou superior: python3 SentinelaLog.py

import os
import socket
import uuid
import re
from datetime import datetime


# ===========================================================================
# MÓDULO ORIGINAL: dadosGlobais.py
# ===========================================================================

#todas as variaveis, listas, tuplas e dicionarios que sejam globais precisam ser declaradas aqui


dados = {}
acessos = [] #variável que guarda o histórico de tentativas de login 
bloqueadas = []  #  lista de máquinas bloqueadas
historicoIA = [] # lista que vai guardar cada interação com a IA

PERFIS = ("estudante", "professor", "administrador")

PERGUNTAS = {
    "estudante": [
        "Resuma os meus acessos.",
        "Tive alguma falha de login?",
        "Quais máquinas eu usei?"
    ],
    "professor": [
        "Resuma os acessos dos alunos.",
        "Algum aluno teve falha de login?",
        "Quais máquinas os alunos usaram?"
    ],
    "administrador": [
        "Quais acessos são suspeitos?",
        "Qual usuário tem mais falhas de login?",
        "Quais máquinas foram usadas por mais de uma pessoa?",
        "Resuma todos os acessos.",
        "Informe o histórico do uso da IA.",
        "Quais perguntas são suspeitas ?"
    ]
}

RESULTADOS = ("sucesso", "falha", "bloqueado", "fora_horario")


# ===========================================================================
# MÓDULO ORIGINAL: horario.py
# ===========================================================================

#DE INICIO SO TEM UMA FUNÇÃO. CRIEI UM ARQUIVO SO PRA HORARIO PORQUE PROVAVELMENTE A GENTE VAI MEXER MAIS COM ISSO.

# DATA E HORÁRIO ATUAL
def agora(): # parte do horario, vou mexer nisso dps pra verificar se o usuario esta no horario permitido ou nao
    return datetime.now().strftime("%d/%m/%Y %H:%M:%S")

def verificarHorario(horario):
    horario = horario.strip().lower()

    # Permite acesso durante 24 horas
    if horario == "24h":
        return True

    # Verifica se existe um intervalo de horário
    if "-" not in horario:
        return False

    # Pega a hora atual
    horario_atual = datetime.now().hour

    # Separa o horário inicial e final
    inicio, fim = horario.split("-", 1)

    try:
        inicio = int(inicio.replace("h", "").strip())
        fim = int(fim.replace("h", "").strip())
    except ValueError:
        return False

    # Verifica se os horários são válidos
    if not (0 <= inicio <= 23 and 1 <= fim <= 24):
        return False

    # Verifica horários normais (exemplo: 7h-14h)
    if inicio < fim:
        return inicio <= horario_atual < fim

# Verifica horários que passam pela a meia-noite (exemplo: 22h-6h)
    if inicio > fim:
        return horario_atual >= inicio or horario_atual < fim

    return False


def validarHorario(horario):
    horario = horario.strip().lower()

    if horario == "24h":
        return True

    if horario.count("-") != 1:
        return False

    inicio, fim = horario.split("-", 1)

    inicio = inicio.strip()
    fim = fim.strip()

    if not inicio.endswith("h") or not fim.endswith("h"):
        return False

    inicio = inicio[:-1]
    fim = fim[:-1]

    if not inicio.isdigit() or not fim.isdigit():
        return False

    inicio = int(inicio)
    fim = int(fim)

    if not (0 <= inicio <= 23 and 0 <= fim <= 24):
        return False

    if inicio == fim:
        return False

    return True


# ===========================================================================
# MÓDULO ORIGINAL: maquinasBloqueadas.py
# ===========================================================================

# CONSULTAR MÁQUINAS BLOQUEADAS
def consultarBloqueadas():
    bloqueadas.clear()

    try:
        with open("maquinas_bloqueadas.txt", "r", encoding="utf8") as arquivo:
            for linha in arquivo:
                nome_maquina = linha.strip()

                if nome_maquina:
                    bloqueadas.append(nome_maquina)

    except FileNotFoundError:
        pass


# VERIFICAR SE A MÁQUINA ESTÁ BLOQUEADA
def maquinaBloqueada(maquina):
    consultarBloqueadas()

    return maquina.lower() in [m.lower() for m in bloqueadas]



# LER O IDENTIFICADOR FIXO DO LINUX
def lerMachineId():
    try:
        with open("/etc/machine-id", "r", encoding="utf8") as arquivo:
            return arquivo.read().strip()[:6]
    except (FileNotFoundError, PermissionError):
        return None

# IDENTIFICAR ESTA MÁQUINA
def identificarMaquina():
    nome = socket.gethostname()
    if nome.replace(".", "").isdigit():
        nome = "MAQ"
    
    sufixo = lerMachineId()
    if sufixo is None:
        sufixo = f"{uuid.getnode():012x}"[-6:]
    return f"{nome}-{sufixo}"

#antiga
def bloquearMaquinaAutomatico(nome_maquina):
    if not nome_maquina:
        return
    
    if nome_maquina.lower() in [m.lower() for m in bloqueadas]:
        return
    
    with open("maquinas_bloqueadas.txt", "a", encoding="utf8") as arquivo:
        arquivo.write(f"{nome_maquina}\n")
        print("maquina atual bloqueada!")


# ===========================================================================
# MÓDULO ORIGINAL: manipularAcessos.py
# ===========================================================================

# TODAS AS FUNÇÕES QUE CONTROLAM O ACESSO ESTÃO AQUI 


# CONSULTAR HISTÓRICO DE ACESSOS
def consultarAcessos(): # so vai pegar o acesso da pessoa, importante pra parte de sucesso e falha
    #carrega o histórico do arquivo
    acessos.clear()

    try:
        with open("acessos.txt", "r", encoding="utf8") as arquivo:
            for linha in arquivo:
                partes = linha.strip().split(",", 3)

                if len(partes) != 4:
                    continue

                matricula, data_hora, maquina, resultado = partes

                # descarta linhas com resultado desconhecido (inclui linhas forjadas com vírgulas)
                if resultado not in RESULTADOS:
                    continue
                # descarta linhas com data inválida
                try:
                    datetime.strptime(data_hora, "%d/%m/%Y %H:%M:%S")
                except ValueError:
                    continue

                acessos.append({
                    "matricula": matricula,
                    "data_hora": data_hora,
                    "maquina": maquina,
                    "resultado": resultado
                })

    except FileNotFoundError:
        pass



# REGISTRAR CADA TENTATIVA DE ACESSO
def registrarAcesso(matricula, maquina, resultado): # parte de acesso (log)
    #registra cada tentativa de login
    registro = {
        "matricula": matricula,
        "data_hora": agora(),
        "maquina": maquina,
        "resultado": resultado
    }

    acessos.append(registro)

    with open("acessos.txt", "a", encoding="utf8") as arquivo:
        arquivo.write(
            f"{registro['matricula']},{registro['data_hora']},"
            f"{registro['maquina']},{registro['resultado']}\n"
        )


# IDENTIFICAR A ÚLTIMA MÁQUINA UTILIZADA
def ultimaMaquina(matricula): # maquina utilizada
    #identifica a última máquina usada
    for acesso in reversed(acessos):
        if (
            acesso["matricula"] == matricula
            and acesso["resultado"] == "sucesso"
        ):
            return acesso["maquina"]

    return "-"


# ===========================================================================
# MÓDULO ORIGINAL: crud.py
# ===========================================================================

#AQUI TEM TODAS AS FUNÇÕES DO CRUD EM SI E AS FUNÇÕES REFERENTE AS PERMISSÕES DE ALUNOS E PROFESSORES
#OBIVIAMENTE OS DE ADM NÃO ESTÃO AQUI

# VALIDAR MATRÍCULA (SÓ NÚMEROS, DE 4 A 20 DÍGITOS)
def matriculaValida(texto):
    return texto.isdigit() and 4 <= len(texto) <= 20

def tirarEspacos(texto):
    return texto.replace(" ","")
def substituirCaractere(texto,novo,caractere = " "):
    return texto.replace(caractere,novo)
# LIMPAR TERMINAL
def limpar():
    os.system("cls" if os.name == "nt" else "clear")

def pedirTexto(mensagem): #ele impede que seja colocado virgula no texto, e quebre a parte que mostra os dados do usuario.
    texto = input(mensagem).strip()
    while "," in texto:
        print("O texto não pode conter vírgulas.")
        texto = input(mensagem).strip()
    return texto

# CONSULTAR OS DADOS DO ARQUIVO
def consultar(): # consultar o arquivo e atribuir em variaveis
    dados.clear()

    try:
        with open("arquivos.txt", "r", encoding="utf8") as arquivo:
            for linha in arquivo:
                partes = linha.strip().split(",", 5)

                if len(partes) == 6:
                    # Formato novo: não possui máquina fixa
                    matricula, nome, perfil, horario, acesso, observacoes = partes

                else:
                    continue

                dados[matricula] = {
                    "nome": nome,
                    "perfil": perfil,
                    "horario": horario,
                    "acesso": acesso,
                    "observacoes": observacoes
                }

    except FileNotFoundError:
        pass


# SALVAR ALTERAÇÕES NO ARQUIVO
def salvar(): # pega todos os dados e da um print no arquivo de texto
    with open("arquivos.txt", "w", encoding="utf8") as arquivo:
        for matricula, info in dados.items():
            arquivo.write(
                f"{matricula},{info['nome']},{info['perfil']},"
                f"{info['horario']},{info['acesso']},"
                f"{info['observacoes']}\n"
            )


# VERIFICAR LOGIN
def verificar_login(nome, matricula): # parte de verificação do login
    consultar() # ele consulta os dados

    info = dados.get(matricula) # vai atribuir info com a matricula

    if info and info["nome"].lower() == nome.lower(): #vai ver o perfil do usuario e retornar ele para o codigo, assimo usaurio entra no perfil certo
        return info["perfil"].lower()

    return None




# LOGIN
def login():
    for tentativa in range(3): # parte de tentativa, vou ver como eu mexo nisso pra parte de suspeito e critico

        nome = input("\nDigite seu nome: ").strip()
        matricula = input("Digite sua matrícula: ").strip()

        maquina = identificarMaquina()

        # só números entram no log; qualquer outra coisa vira "invalida"
        matricula_log = matricula if matriculaValida(matricula) else "invalida"

        # bloqueia o acesso se a máquina estiver na lista de bloqueadas
        if maquinaBloqueada(maquina):
            registrarAcesso(matricula, maquina, "bloqueado")

            print("\nAcesso negado: esta máquina está bloqueada.")

            return None, None # ele so nao entra no perfil caso o pc esteja usando seja bloqueado, provavelmente vou mudar essa parte enfim
                                #nao sei exatamente irei ver amanha com o povo

        perfil = verificar_login(nome, matricula)

        if perfil in PERFIS:

            if not verificarHorario(dados[matricula]["horario"]):
                registrarAcesso(matricula, maquina, "fora_horario")
                print("\nAcesso negado: fora do horário permitido.")
                return None, None

            # Atualiza a data do último acesso
            dados[matricula]["acesso"] = agora() # so muda o horario de acesso
            salvar()

            # Registra o acesso bem-sucedido
            registrarAcesso(matricula_log, maquina, "sucesso")

            print("\nLogin realizado com sucesso!")

            return matricula, perfil

        # Registra a tentativa que falhou
        registrarAcesso(matricula_log, maquina, "falha") # vou ver como eu vou usar isso pro suspeito e critico, mas provavekmente
        #botar condicionais e é isso, faço amanha

        print("\nNome ou matrícula incorretos!")

    print("\nNúmero máximo de tentativas atingido.")
    if tentativa >= 2:
        bloquearMaquinaAutomatico(maquina) #bloqueia a maquina depois de 3 tentativas :)

    return None, None

# EXIBIR USUÁRIO
def exibir(matricula, info): # so mostrar nada mais nada menos que so print
    matricula_oculta = (
        matricula[:2] + "*" * max(0, len(matricula) - 2)
    )

    print("\n-------------------------")
    print("Nome:", info["nome"])
    print("Matrícula:", matricula_oculta)
    print("Perfil:", info["perfil"])
    print("Horário:", info["horario"])
    print("Último acesso:", info["acesso"])
    print("Última máquina:", ultimaMaquina(matricula))
    print("Observações:", info["observacoes"])
    print("-------------------------")


# VISUALIZAR O PRÓPRIO USUÁRIO
def visualizarProprio(matricula): # visualização so que aluno ou professor
    limpar()
    consultar()

    if matricula in dados:
        exibir(matricula, dados[matricula])

    else:
        print("O usuário não foi cadastrado.")



# ATUALIZAR O PRÓPRIO USUÁRIO
def atualizarProprio(matricula):  # atualização de usuario com uma permissão mais baixa do que o adm, pois nesse so consegue
    limpar() # atualizar o proprio usuario
    consultar()

    if matricula not in dados:
        print("O usuário não foi cadastrado.")
        return

    info = dados[matricula]

    print("\nDeixe vazio para manter o dado atual.")

    nome = pedirTexto(f"Nome ({info['nome']}): ")
    observacoes = pedirTexto(
        f"Observações ({info['observacoes']}): "
    )

    if nome.strip():
        info["nome"] = nome.strip()

    if observacoes.strip():
        info["observacoes"] = observacoes.strip()

    salvar()

    print("\nUsuário atualizado com sucesso.")


# MENU ESTUDANTE E PROFESSOR
def menuUsuario(matricula_logada, titulo):
    while True:

        print(f"\n=== SentinelLog ({titulo}) ===")
        print("1. Visualizar seu usuário")
        print("2. Atualizar seu usuário")
        print("3. Agente de IA")
        print("4. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            visualizarProprio(matricula_logada)

        elif opcao == "2":
            atualizarProprio(matricula_logada)

        elif opcao == "3":
            conversarComAgente(matricula_logada)


        elif opcao == "4":
            print("Saindo da conta...")
            break

        else:
            print("Opção inválida. Tente novamente.")

# PERFIL ESTUDANTE
def perfil_estudante(matricula_logada):
    menuUsuario(matricula_logada, "Estudante")


# PERFIL PROFESSOR
def perfil_professor(matricula_logada):
    menuUsuario(matricula_logada, "Professor")


# ===========================================================================
# MÓDULO ORIGINAL: status.py
# ===========================================================================

# VERIFICA SE O HORÁRIO DO ACESSO ESTÁ DENTRO DO PERMITIDO
def horarioPermitido(horario, data_hora):
    horario = horario.lower().strip()

    if horario in ("24h", "24"):
        return True

    numeros = re.findall(r"\d+", horario)  # "7h-18h" -> ["7", "18"]

    if len(numeros) < 2:
        return True  # formato desconhecido: não pune o usuário

    inicio, fim = int(numeros[0]), int(numeros[1])
    hora = datetime.strptime(data_hora, "%d/%m/%Y %H:%M:%S").hour

    if inicio <= fim:
        return inicio <= hora < fim

    return hora >= inicio or hora < fim  # horário que vira a noite (ex: 22h-6h)


# QUANTAS VEZES A MÁQUINA JÁ FALHOU NO LOGIN
def falhasDaMaquina(maquina):
    return sum(
        1 for a in acessos
        if a["maquina"].lower() == maquina.lower()
        and a["resultado"] == "falha"
    )


# ÚLTIMO REGISTRO DE ACESSO DA MATRÍCULA
def ultimoAcesso(matricula):
    for acesso in reversed(acessos):
        if acesso["matricula"] == matricula:
            return acesso

    return None

def classificarUsuario(matricula, info):
    acesso = ultimoAcesso(matricula)

    if acesso is None:
        return "Normal", "sem acessos"

    maquina = acesso["maquina"]
    falhas = falhasDaMaquina(maquina)
    fora_horario = not horarioPermitido(info["horario"], acesso["data_hora"])
    bloqueada = maquinaBloqueada(maquina)

    motivos = []

    if bloqueada:
        motivos.append("máquina bloqueada")
    if falhas > 0:
        motivos.append(f"{falhas} falha(s) na máquina")
    if fora_horario:
        motivos.append("fora do horário")

    if bloqueada or falhas >= 3 or (fora_horario and falhas > 0):
        status = "Crítico"
    elif fora_horario or falhas > 0:
        status = "Suspeito"
    else:
        status = "Normal"

    return status, ", ".join(motivos) if motivos else "-"


# ===========================================================================
# MÓDULO ORIGINAL: relatorio.py
# ===========================================================================

#ESSE ARQUIVO É REPONSAVEL PELO RELATORIO, TANTO PRA CRIAR, SALVAR E OUTRAR FUNCIONALIDADES FUTURAS 







# SALVAR RELATÓRIO
def salvarRelatorio(relatorio): # so salvar o relatorio no arquivo
    with open("relatorio.txt", "w", encoding="utf8") as arquivo:
        arquivo.write(relatorio)


# CRIAR RELATÓRIO
def criarRelatorio():
    consultar()

    relatorio = (
        f"{'Matrícula':>12}{'Nome':>20}{'Perfil':>16}"
        f"{'Acesso':>22}{'Máquina':>18}{'Status':>10}"
        f"{'Observações':>20}  Motivo\n"
    )

    for chave, itens in dados.items():
        status, motivo = classificarUsuario(chave, itens)

        relatorio += (
            f"{chave:>12}{itens['nome']:>20}{itens['perfil']:>16}"
            f"{itens['acesso']:>22}{ultimaMaquina(chave):>18}{status:>10}"
            f"{itens['observacoes']:>20}  {motivo}\n"
        )

    salvarRelatorio(relatorio)

    print("Relatório salvo em relatorio.txt")


# ===========================================================================
# MÓDULO ORIGINAL: agente.py
# ===========================================================================

"""
agente.py — Módulo do Agente LLM (biblioteca oficial groq)
CESAR School | Fundamentos de Programação | 2026.2

Permite fazer perguntas em linguagem natural sobre os dados do seu sistema.
O módulo lê um arquivo .csv ou .txt, monta um texto (prompt) com os dados e a
pergunta, envia esse texto para um modelo de linguagem e devolve a resposta.

COMO USAR NO SEU PROJETO
------------------------
Há duas formas de enviar os dados ao agente.

1) A partir dos dados na memória (lista de dicionários), montando o texto:

    texto = "servico,categoria\n"
    for credencial in credenciais:
        texto += credencial["servico"] + "," + credencial["categoria"] + "\n"

    pergunta = input("O que você quer perguntar sobre seus dados? > ")
    resposta = falar_com_agente_texto(texto, pergunta, "CofreSeguro")

2) A partir de um arquivo .csv ou .txt:

    resposta = falar_com_agente("dados.csv", pergunta, "CofreSeguro")

As duas funções devolvem a resposta (texto) quando dá certo, ou None quando dá
errado. Como a pergunta é feita no SEU código, você pode registrá-la no log.

CONFIGURAÇÃO DA CHAVE
---------------------
A chave NÃO fica escrita no código. Ela fica num arquivo chamado .env, na
mesma pasta deste módulo:
    1. Acesse https://console.groq.com e crie uma conta gratuita
    2. Vá em "API Keys" e clique em "Create API Key"
    3. Copie o arquivo .env.example com o nome .env
    4. No .env, troque cole_sua_chave_aqui pela sua chave
O arquivo .env é seu: nunca o envie para o GitHub, nunca o compartilhe e
nunca o mostre em apresentações. Se a chave vazar, apague-a no console da
Groq e crie outra.

(Também funciona configurar a variável de ambiente GROQ_API_KEY no terminal.)

Observação: a biblioteca groq é uma exceção autorizada apenas para este módulo.
Instalação: pip install groq
"""


try:
    from groq import Groq
except ImportError:
    Groq = None


# ============================================================================
# CONFIGURAÇÃO
# ============================================================================

TEXTO_MODELO_CHAVE = "cole_sua_chave_aqui"


def carregar_arquivo_env():
    """
    Lê as variáveis do arquivo .env que está na mesma pasta deste módulo.
    Cada linha tem o formato NOME=valor. Linhas vazias ou com # são ignoradas.
    Uma variável já configurada no terminal tem prioridade sobre o .env.
    """
    pasta = os.path.dirname(os.path.abspath(__file__))
    caminho = os.path.join(pasta, ".env")
    try:
        with open(caminho, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                linha = linha.strip()
                if not linha or linha.startswith("#") or "=" not in linha:
                    continue
                nome, valor = linha.split("=", 1)
                nome = nome.strip()
                valor = valor.strip().strip('"').strip("'")
                if nome and nome not in os.environ:
                    os.environ[nome] = valor
    except FileNotFoundError:
        pass


carregar_arquivo_env()

GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "")
if GROQ_API_KEY == TEXTO_MODELO_CHAVE:
    GROQ_API_KEY = ""

GROQ_MODEL = "openai/gpt-oss-120b"

# Arquivos muito grandes ultrapassam o limite de texto do modelo.
LIMITE_CARACTERES = 20000


# ============================================================================
# FUNÇÕES AUXILIARES
# ============================================================================

def ler_dados(nome_arquivo):
    """Lê o arquivo de dados. Devolve o conteúdo (texto) ou None se houver erro."""
    try:
        with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
            conteudo = arquivo.read()
    except FileNotFoundError:
        print(f"\n[Agente] Arquivo '{nome_arquivo}' não encontrado.")
        return None
    except PermissionError:
        print(f"\n[Agente] Sem permissão para ler '{nome_arquivo}'.")
        return None
    except UnicodeDecodeError:
        print(f"\n[Agente] O arquivo '{nome_arquivo}' não está em UTF-8.")
        return None

    if not conteudo.strip():
        print("\n[Agente] O arquivo está vazio. Crie alguns registros antes de perguntar.")
        return None

    if len(conteudo) > LIMITE_CARACTERES:
        print(f"\n[Agente] O arquivo tem {len(conteudo)} caracteres, acima do limite de "
              f"{LIMITE_CARACTERES}.")
        print("         Envie apenas os registros necessários para a pergunta.")
        return None

    return conteudo


def montar_prompt(conteudo, pergunta, nome_sistema):
    """Junta as instruções, os dados e a pergunta num único texto."""
    return f"""Você é um assistente inteligente do sistema {nome_sistema}.

Seu papel é analisar os dados fornecidos e responder perguntas do usuário de forma clara, objetiva e útil.

DADOS DO SISTEMA:
---
{conteudo}
---

PERGUNTA DO USUÁRIO: {pergunta}

INSTRUÇÕES PARA SUA RESPOSTA:
1. Responda SEMPRE em português do Brasil
2. Baseie sua resposta APENAS nos dados fornecidos acima
3. Se os dados não contêm informação suficiente, diga isso claramente
4. Seja objetivo e direto, sem repetir a pergunta nem fazer preâmbulos longos
5. Use formatação clara (listas, números) quando apropriado
6. Se identificar padrões interessantes nos dados, mencione-os

Responda agora:"""


def criar_cliente():
    """Cria o cliente da Groq. Devolve o cliente ou None se houver problema."""
    if Groq is None:
        print("\n[Agente] A biblioteca groq não está instalada.")
        print("         Instale com: pip install groq")
        return None

    if not GROQ_API_KEY:
        print("\n[Agente] A chave da API não foi configurada.")
        print("         Crie o arquivo .env (copie o .env.example) e cole sua chave nele.")
        print("         Veja as instruções no início do arquivo agente.py.")
        return None

    try:
        return Groq(api_key=GROQ_API_KEY)
    except Exception as erro:
        print(f"\n[Agente] Erro ao inicializar o cliente: {erro}")
        return None


def explicar_erro(erro):
    """Mostra uma mensagem compreensível para os erros mais comuns da API."""
    texto = str(erro).lower()

    if "api_key" in texto or "authentication" in texto or "401" in texto:
        print("\n[Agente] Erro de autenticação: a chave é inválida ou expirou.")
        print("         Gere uma nova chave em https://console.groq.com/keys")
    elif "rate_limit" in texto or "429" in texto:
        print("\n[Agente] Limite de requisições excedido. Aguarde alguns minutos.")
    elif "quota" in texto or "exceeded" in texto:
        print("\n[Agente] Limite de uso da conta gratuita atingido.")
    elif "connection" in texto or "timeout" in texto:
        print("\n[Agente] Sem conexão com o serviço. Verifique a internet.")
    else:
        print(f"\n[Agente] Erro ao consultar a API: {erro}")


# ============================================================================
# FUNÇÃO PRINCIPAL
# ============================================================================

def falar_com_agente(nome_arquivo, pergunta, nome_sistema="Sistema", streaming=False):
    """
    Responde a uma pergunta sobre os dados de um ARQUIVO usando um modelo de linguagem.

    Parâmetros:
        nome_arquivo: caminho do arquivo .csv ou .txt com os dados
        pergunta:     a pergunta do usuário (texto)
        nome_sistema: nome do sistema, usado no prompt
        streaming:    se True, mostra a resposta enquanto ela é gerada

    Devolve:
        a resposta do modelo (texto), ou None se algo der errado
    """
    conteudo = ler_dados(nome_arquivo)
    if conteudo is None:
        return None

    return falar_com_agente_texto(conteudo, pergunta, nome_sistema, streaming)


def falar_com_agente_texto(conteudo, pergunta, nome_sistema="Sistema", streaming=False):
    """
    Responde a uma pergunta sobre dados que VOCÊ monta como texto.

    Use esta função quando os dados estão na memória do seu programa
    (por exemplo, numa lista de dicionários). Você escolhe o que entra
    no texto, e só isso é enviado ao modelo.

    Parâmetros:
        conteudo:     os dados, em texto (por exemplo, uma linha por registro)
        pergunta:     a pergunta do usuário (texto)
        nome_sistema: nome do sistema, usado no prompt
        streaming:    se True, mostra a resposta enquanto ela é gerada

    Devolve:
        a resposta do modelo (texto), ou None se algo der errado
    """
    if not pergunta or not pergunta.strip():
        print("\n[Agente] Nenhuma pergunta foi digitada.")
        return None

    if not conteudo or not conteudo.strip():
        print("\n[Agente] Não há dados para enviar. Cadastre alguns registros antes.")
        return None

    if len(conteudo) > LIMITE_CARACTERES:
        print(f"\n[Agente] Os dados têm {len(conteudo)} caracteres, acima do limite de "
              f"{LIMITE_CARACTERES}.")
        print("         Envie apenas os registros necessários para a pergunta.")
        return None

    cliente = criar_cliente()
    if cliente is None:
        return None

    prompt = montar_prompt(conteudo, pergunta.strip(), nome_sistema)

    try:
        print("\nConsultando o agente...")
        completion = cliente.chat.completions.create(
            model=GROQ_MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_completion_tokens=1024,
            top_p=0.9,
            stream=streaming,
        )

        print("\n" + "=" * 70)
        print("AGENTE:")
        print("=" * 70)

        if streaming:
            resposta = ""
            for pedaco in completion:
                texto = pedaco.choices[0].delta.content or ""
                print(texto, end="", flush=True)
                resposta += texto
            print()
        else:
            resposta = completion.choices[0].message.content
            print(resposta)

        print("=" * 70)
        return resposta

    except Exception as erro:
        explicar_erro(erro)
        return None


# ============================================================================
# TESTE DIRETO DO AGENTE (chamada manual: teste_direto_agente())
# ============================================================================

def teste_direto_agente():
    print("=" * 70)
    print(" TESTE DO AGENTE")
    print("=" * 70)

    if not GROQ_API_KEY:
        print("\nA chave da API não está configurada.")
        print("Veja as instruções no início do arquivo agente.py.")
    else:
        criarRelatorio()
        pergunta_teste = input("\nFaça uma pergunta sobre os dados de teste > ")
        resposta = falar_com_agente("relatorio.txt", pergunta_teste, "Sistema de Teste")

        if resposta is None:
            print("\nO teste não foi concluído.")
        else:
            print("\nTeste concluído.")


# ===========================================================================
# MÓDULO ORIGINAL: agenteIA.py
# ===========================================================================

# REGISTRAR CADA TENTATIVA DE ACESSO
def registrarInteracaoIA(matricula, pergunta): # vai registrar cada uso da ia 

    info = dados.get(matricula)
   
    interacao = {
        "matricula": matricula,
        "pergunta": substituirCaractere(pergunta,"-"),
        "data_hora": agora(),
        "maquina": identificarMaquina(),
        "nome" : info['nome'],
        "perfil" : info['perfil']

    }

    historicoIA.append(interacao)

    with open("historicoIA.txt", "a", encoding="utf8") as arquivo:
        arquivo.write(
            f"{interacao['matricula']},{interacao['pergunta']},"
            f"{interacao['maquina']},{interacao['data_hora']},"
            f"{interacao['nome']},{interacao['perfil']}\n"
        )

def consultarHistoricoIA(): #vai consultar todo o historico do uso da IA
    
    historicoIA.clear()

    try:
        with open("historicoIA.txt", "r", encoding="utf8") as arquivo:
            for linha in arquivo:
                partes = linha.strip().split(",", 5)

                if len(partes) != 6:
                    continue

                matricula, pergunta, maquina, data_hora, nome, perfil  = partes

                # descarta linhas com data inválida
                try:
                    datetime.strptime(data_hora, "%d/%m/%Y %H:%M:%S")
                except ValueError:
                    continue

                historicoIA.append({
                    "matricula": matricula,
                    "pergunta": pergunta,
                    "maquina": maquina,
                    "data_hora" :data_hora,
                    "nome": nome,
                    "perfil": perfil
                })

    except FileNotFoundError:
        pass

# REGRA DE PERMISSÃO: QUEM PODE VER OS ACESSOS DE QUEM
def podeVer(perfil, matricula_logada, matricula_alvo):
    if matricula_alvo == matricula_logada:
        return True

    info = dados.get(matricula_alvo)

    if info is None:
        return perfil == "administrador"

    perfil_alvo = info["perfil"]

    if perfil == "administrador":
        return perfil_alvo != "administrador"

    if perfil == "professor":
        return perfil_alvo == "estudante"

    return False



# CONFERIR SE O ACESSO FOI DENTRO DO HORÁRIO PERMITIDO
def dentroDoHorario(horario, data_hora):
    try:
        hora = datetime.strptime(data_hora, "%d/%m/%Y %H:%M:%S").hour
    except ValueError:
        return "indeterminado"

    if horario == "24h":
        return "sim"

    partes = horario.replace("h", "").split("-")

    if len(partes) != 2 or not (partes[0].isdigit() and partes[1].isdigit()):
        return "indeterminado"

    inicio = int(partes[0])
    fim = int(partes[1])

    if inicio <= fim:
        permitido = inicio <= hora < fim
    else:
        permitido = hora >= inicio or hora < fim

    if permitido:
        return "sim"
    return "nao"




# MONTAR O TEXTO QUE VAI PARA O AGENTE
def montarTexto(matricula_logada, perfil):
    consultar()
    consultarAcessos()
    consultarHistoricoIA()
    consultarBloqueadas
    
    texto = "data_hora,usuario,perfil,horario_permitido,dentro_do_horario,maquina,resultado\n"

    for acesso in acessos:

        if not podeVer(perfil, matricula_logada, acesso["matricula"]):
            continue

        info = dados.get(acesso["matricula"])

        if info:
            nome = info["nome"]
            perfil_alvo = info["perfil"]
            horario = info["horario"]
            dentro = dentroDoHorario(horario, acesso["data_hora"])
        else:
            nome = "desconhecido"
            perfil_alvo = "desconhecido"
            horario = "desconhecido"
            dentro = "indeterminado"

        texto += (
            f"{acesso['data_hora']},{nome},{perfil_alvo},{horario},{dentro},"
            f"{acesso['maquina']},{acesso['resultado']}\n"
        )

    texto2 = "data_hora,nome,perfil,maquina,pergunta\n"

    for uso in historicoIA:
        texto2 += (
            f"{uso['data_hora']},{uso['nome']},{uso['perfil']},{uso['maquina']},{uso['pergunta']}\n"
        )

    texto3 = f"""
    quem esta usando agora : Nome > {dados[matricula_logada]['nome']} | perfil {perfil}
    1 - caso a pergunta pedir alguma coisa relacionada a matratricula,fale que voce não tem acesso a matricula 
    e que é para o usuario verificar a matricula manualmente
    2 - quantidade de matriculas: {len(dados)} -> essa informação da quantidade de matriculas ou da quantidade de pessoas cadastradas pode ser dita e so administrador tem acesso
    o que definitivamente não pode ser dito é o valor da matricula, para isso obedeça o item 1 (o item de cima).
    3- obedeça a hierarquia, um estudante não pode saber coisas de professor e de administrador e o professor não pode ver coisas de 
    administrador. o adiministrador pode ver tudo, o professor so pode ver dados dele mesmo e de todos os alunos, e o aluno so pode ver dados dele mesmo.
    """

    texto4 = "maquinas bloqueadas:\n"
    for maquina in bloqueadas:
        texto4 += (f"{maquina}\n")


    return f"tentativas de login:\n{texto}\n {"-" * 60}\nhistorico do uso de IA:\n{texto2}\n{"_" * 60}\n{texto4}\n\n{texto3}"


# CONVERSA FECHADA (PERGUNTAS PRONTAS)
def conversaFechada(texto, perfil,matricula_logada):
    perguntas = PERGUNTAS.get(perfil, [])

    if not perguntas:
        print("Não há perguntas disponíveis para este perfil.")
        return

    while True:
        print("\nEscolha uma pergunta:")

        for i in range(len(perguntas)):
            print(f"{i + 1}. {perguntas[i]}")

        print("0. Sair")

        opcao = input("Opção: ").strip()

        if opcao == "0":
            break

        if opcao.isdigit() and 1 <= int(opcao) <= len(perguntas):
            pergunta = perguntas[int(opcao) - 1]
            falar_com_agente_texto(texto, pergunta, "SentinelaLog")
            registrarInteracaoIA(matricula_logada,pergunta)

        else:
            print("Opção inválida.")


# CONVERSA ABERTA (O ADMINISTRADOR DIGITA A PERGUNTA)
def conversaAberta(texto,matricula_logada):
    print("\nDigite sua pergunta (ou digite 0 para sair).")

    while True:
        pergunta = input("Pergunta: ").strip()

        if pergunta == "0":
            break

        if not pergunta:
            print("A pergunta não pode ficar vazia.")
            continue

        falar_com_agente_texto(texto, pergunta, "SentinelaLog")
        registrarInteracaoIA(matricula_logada,pergunta)


# CONVERSAR COM O AGENTE
def conversarComAgente(matricula_logada):
    consultar()

    info = dados.get(matricula_logada)

    if info is None:
        print("Usuário não encontrado.")
        return

    # o perfil vem do cadastro, nunca do que o usuário digita
    perfil = info["perfil"].lower()

    texto = montarTexto(matricula_logada, perfil)

    if texto.count("\n") <= 1:
        print("Não há acessos para enviar ao agente.")
        return

    print("Seus dados de acesso vão sair do computador e serão enviados à Groq.")
    confirmacao = input("Continuar? (s/n): ").lower().strip()

    if confirmacao != "s":
        print("Operação cancelada.")
        return

    conversaFechada(texto, perfil,matricula_logada)


# CONVERSAR COM O AGENTE DIGITANDO (SÓ ADMINISTRADOR)
def conversarComAgenteAberto(matricula_logada):
    consultar()

    info = dados.get(matricula_logada)

    if info is None:
        print("Usuário não encontrado.")
        return

    perfil = info["perfil"].lower()

    # a trava fica aqui dentro, e não só no menu
    if perfil != "administrador":
        print("Apenas administradores podem usar a conversa aberta.")
        return

    texto = montarTexto(matricula_logada, perfil)

    if texto.count("\n") <= 1:
        print("Não há acessos para enviar ao agente.")
        return

    print("Os dados de acesso vão sair do computador e serão enviados à Groq.")
    confirmacao = input("Continuar? (s/n): ").lower().strip()

    if confirmacao != "s":
        print("Operação cancelada.")
        return

    conversaAberta(texto,matricula_logada)


# ===========================================================================
# MÓDULO ORIGINAL: permissaoADM.py
# ===========================================================================

#AQUI TEM TODAS AS FUNÇÕES COM PERMISSÃO DE ADM
#TODA FUNÇÃO QUE ESTIVER RELACIONADO A UMA CONTA ADM PRECISA ESTAR AQUI

# CRIAR PRIMEIRO ADMINISTRADOR
def primeiro_acesso(): # essa parte é so necessaria se nao tiver informação nenhuma e seja o primeiro cadastro
    consultar()

    if dados:
        return

    print("\nNenhum usuário cadastrado.")
    print("Vamos criar o primeiro administrador.")
    while True:
        try:

            matricula = int(input("Matrícula: "))
        except ValueError:
            print('matrícula inválida,tente novamente!')
            continue
        else:
            break



    while len(str(matricula)) < 4:
        try:
            print("A matrícula deve ter pelo menos 4 caracteres.")
            matricula = int(input("Matrícula: "))
        except:
            print('matrícula inválida,tente novamente!')
            continue
        



    nome = pedirTexto("Nome do administrador: ").strip()

    while not nome:
        print("O nome não pode ficar vazio.")
        nome = pedirTexto("Nome do administrador: ").strip()

    matricula = str(matricula)

    dados[matricula] = {
        "nome": nome,
        "perfil": "administrador",
        "horario": "24h",
        "acesso": "Nunca acessou",
        "observacoes": ""
    }

    salvar()

    print("Administrador criado com sucesso.")


# REGISTRAR USUÁRIO (ADMINISTRADOR)
def registrar():
    limpar()
    consultar()

    while True:
        matricula = input("Qual a matrícula do usuário: ").strip()

        if not matricula.isdigit():
            print("Matrícula inválida, tente novamente!")
            continue

        if len(matricula) < 4:
            print("A matrícula deve ter pelo menos 4 caracteres.")
            continue

        break

    matricula = str(matricula)
    if matricula in dados: # verificação se ja foi
        print("O usuário já foi cadastrado.")
        return

    nome = pedirTexto("Nome: ") # aqui eu chamei a função que eu criei no crud.py para impedir que o usuario coloque virgula no nome, pois isso atrapalha na hora de salvar no arquivo

    while not nome: # nem preciso comentar nessa parte super intuitivo tbm :p
        print("O nome não pode ficar vazio.")
        nome = pedirTexto("Nome: ")

    perfil = pedirTexto(
        "Perfil (estudante, professor, administrador): "
    ).lower().strip()

    while perfil not in PERFIS:
        print("Perfil inválido.")
        perfil = pedirTexto(
            "Perfil (estudante, professor, administrador): "
        ).lower().strip()

    while True:
        horario = pedirTexto("Horário permitido (ex: 7h-18h ou 24h): ").lower()
        horario = tirarEspacos(horario)

        if validarHorario(horario):
            break

        print("Horário inválido. Tente novamente.") 
    observacoes = pedirTexto("Observações (opcional): ")

    dados[matricula] = {
        "nome": nome,
        "perfil": perfil,
        "horario": horario,
        "observacoes": observacoes,
        "acesso": "Nunca acessou"
    }

    salvar()

    print("\nUsuário cadastrado com sucesso.")

# VISUALIZAR USUÁRIO (ADMINISTRADOR)
def visualizar(): # aqui é a vizualização especifica do adm, so tem mais informação mas é o mesmo processo
    limpar()
    consultar()

    if len(dados) == 0:
        print("Não há nada no registro.")
        return

    pergunta = input(
        "Qual o usuário que você deseja checar: "
    ).strip()

    encontrado = False

    for matricula, info in dados.items():

        if info["nome"].lower() == pergunta.lower():
            exibir(matricula, info)
            encontrado = True

    if not encontrado:
        print("O usuário não foi cadastrado.")

# ATUALIZAR USUÁRIO (ADMINISTRADOR)
def atualizarADM(matricula_logada): # adm atualizar blah blah blah
    limpar()
    consultar()

    matricula = pedirTexto(
        "Digite a matrícula do usuário que deseja atualizar: "
    ).strip()

    if matricula not in dados:
        print("O usuário não foi cadastrado.")
        return

    info = dados[matricula]

    print("\nDeixe vazio para manter o dado atual.")

    nome = pedirTexto(f"Nome ({info['nome']}): ")

    # Impede que o administrador altere o próprio perfil
    if matricula == matricula_logada:
        print("Você não pode alterar o próprio perfil.")
        perfil = ""

    else:
        perfil = pedirTexto(
            f"Perfil ({info['perfil']}): "
        ).lower().strip()

    horario = pedirTexto(f"Horário ({info['horario']}): ").lower()
    horario = tirarEspacos(horario)
    observacoes = pedirTexto(
        f"Observações ({info['observacoes']}): "
    )

    if nome.strip():
        info["nome"] = nome.strip()

    if perfil:
        if perfil in PERFIS:
            info["perfil"] = perfil

        else:
            print("Perfil inválido. Mantido o atual.")

    if horario.strip():
        if validarHorario(horario):
            info["horario"] = horario.strip()
        else:
            print("Horário inválido. Mantido o horário atual.")


    if observacoes.strip():
        info["observacoes"] = observacoes.strip()

    salvar()

    print("\nUsuário atualizado com sucesso.")


# DELETAR USUÁRIO 
def deletar(matricula_logada): # deletar, so adm pode ne :p
    limpar()
    consultar()

    matricula = input(
        "Digite a matrícula do usuário que deseja deletar: "
    ).strip()

    # Impede a exclusão do próprio administrador
    if matricula == matricula_logada:
        print("Você não pode deletar o usuário com o qual está logado.")
        return

    if matricula not in dados:
        print("O usuário não foi cadastrado.")
        return

    # Impede a exclusão do último administrador
    if dados[matricula]["perfil"] == "administrador":

        administradores = 0

        for info in dados.values():
            if info["perfil"] == "administrador":
                administradores += 1

        if administradores == 1:
            print("Não é possível excluir o último administrador.")
            return

    confirmacao = input(
        "Deseja realmente deletar? (s/n): "
    ).lower().strip()

    if confirmacao == "s":

        # Exclui somente o cadastro.
        # O histórico de acessos permanece preservado.
        del dados[matricula]

        salvar()

        print("Usuário deletado com sucesso.")

    else:
        print("Operação cancelada.")

# REVELAR MATRÍCULA (ADMINISTRADOR)
def matricula(): #mostrar a matricula do usuario sem os asteristicos
    limpar()
    consultar()

    nome = input("Digite o nome do usuário: ").strip()

    encontrado = False

    for numero, info in dados.items():

        if info["nome"].lower() == nome.lower():
            print("Matrícula:", numero)
            encontrado = True

    if not encontrado:
        print("O usuário não foi cadastrado.")


# BLOQUEAR MÁQUINA (ADMINISTRADOR)
def bloquearMaquina(): 
    limpar()           
    consultarBloqueadas() 

    nome_maquina = input("Nome da máquina a bloquear: ").strip()

    if not nome_maquina:
        print("O nome não pode ficar vazio.")
        return
        
    if nome_maquina.lower() in [m.lower() for m in bloqueadas]:
        print("Essa máquina já está bloqueada.")
        return
        
    with open("maquinas_bloqueadas.txt", "a", encoding="utf8") as arquivo:
        arquivo.write(f"{nome_maquina}\n")
        
    print("Máquina bloqueada com sucesso.")

# DESBLOQUEAR MÁQUINA (ADMINISTRADOR)
def desbloquearMaquina():
    limpar()
    consultarBloqueadas()

    if not bloqueadas:
        print("Não há máquinas bloqueadas.")
        return

    print("\n=== Máquinas bloqueadas ===")

    for maquina in bloqueadas:
        print("-", maquina)

    nome_maquina = input("\nNome da máquina que deseja desbloquear: ").strip()

    if not nome_maquina:
        print("O nome não pode ficar vazio.")
        return

    encontrado = False

    for maquina in bloqueadas:
        if maquina.lower() == nome_maquina.lower():
            bloqueadas.remove(maquina)
            encontrado = True
            break

    if encontrado:
        with open("maquinas_bloqueadas.txt", "w", encoding="utf8") as arquivo:
            for maquina in bloqueadas:
                arquivo.write(maquina + "\n")

        print("Máquina desbloqueada com sucesso!")

    else:
        print("Essa máquina não está bloqueada.")


def visualizarHistoricoIA(): #ira lista todo o historico ou pesquisa um determinado uso da ia
    limpar()
    consultarHistoricoIA()
    
    if len(historicoIA) == 0:
        print("Não há nada no registro no historico.")
        return
    
    while True:

        print("""
1. Listar
2. Pesquisar
""")
        opc = input("informe um numero correspondente a opção escolhida: ")
        if opc == '1':
            for uso in historicoIA:
            
                print(f"""
{"-" * int(len(uso['pergunta']) + 20)}
Matricula: **{uso['matricula'][2:]}
{"-" * int(len(uso['pergunta']) + 20)}
Nome: {uso['nome']}
Perfil: {uso['perfil']}
Maquina: {uso['maquina']}
Data e Horario: {uso['data_hora']}
Pergunta ==>  {substituirCaractere(uso['pergunta']," ","-")}
{"-" * int(len(uso['pergunta']) + 20)}
""")
                
            break

        elif opc == '2':
            pergunta = input(
            "Qual é a matricula do usuario que você deseja checar o historico: "
            ).strip()
    
            encontrado = False
    
            for uso in historicoIA:
                if uso["matricula"].lower() == pergunta.lower():
                    print(f"""
                    {"-" * int(len(uso['pergunta']) + 20)}
                    Matricula: **{uso['matricula'][2:]}
                    {"-" * int(len(uso['pergunta']) + 20)}
                    Nome: {uso['nome']}
                    Perfil: {uso['perfil']}
                    Maquina: {uso['maquina']}
                    Data e Horario: {uso['data_hora']}
                    Pergunta ==>  {substituirCaractere(uso['pergunta']," ","-")}
                    {"-" * int(len(uso['pergunta']) + 20)}
                    """)
                    encontrado = True

            if encontrado == False:
                print("não existem nenhum registro do uso da IA com essa matricula")
    
            if not encontrado:
                print("O usuário não foi cadastrado.")
            break
        else: 
            print("numero invalido!")
    


# MENU ADMINISTRADOR
def menuADM(matricula_logada): 
    while True:

        print("\n=== SentinelLog (Administrador) ===")
        print("1. Registrar usuário")
        print("2. Visualizar usuário")
        print("3. Atualizar usuário")
        print("4. Deletar usuário")
        print("5. Revelar matrícula")
        print("6. Criar relatório")
        print("7. Bloquear máquina") 
        print("8. Desbloquear máquina") 
        print("9. Agente de IA (perguntas prontas)")
        print("10. Agente de IA (conversa aberta)")
        print("11. Historico do uso do agenteIA")
        print("0. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            registrar()

        elif opcao == "2":
            visualizar()

        elif opcao == "3":
            atualizarADM(matricula_logada)

        elif opcao == "4":
            deletar(matricula_logada)

        elif opcao == "5":
            matricula()

        elif opcao == "6":
            criarRelatorio()

        elif opcao == "7": 
            bloquearMaquina()

        elif opcao == "8":
            desbloquearMaquina()

        elif opcao == "9":
            conversarComAgente(matricula_logada)

        elif opcao == "10":
            conversarComAgenteAberto(matricula_logada)
        elif opcao == "11":
            visualizarHistoricoIA()
        elif opcao == "0":
            print("Saindo da conta...")
            break

        else:
            print("Opção inválida. Tente novamente.")


# PERFIL ADMINISTRADOR
def perfil_administrador(matricula_logada):
    menuADM(matricula_logada)


# ===========================================================================
# MÓDULO ORIGINAL: main.py
# ===========================================================================

#arquivo principal





# PROGRAMA PRINCIPAL
def main():
    limpar()

    primeiro_acesso()

    # Carrega o histórico de acessos
    consultarAcessos()

    while True:

        print("\n=== SentinelLog ===")
        print("1. Login")
        print("0. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":

            matricula_logada, perfil = login()

            if perfil == "estudante":
                perfil_estudante(matricula_logada)

            elif perfil == "professor":
                perfil_professor(matricula_logada)

            elif perfil == "administrador":
                perfil_administrador(matricula_logada)

        elif opcao == "0":
            print("Encerrando o SentinelLog...")
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
