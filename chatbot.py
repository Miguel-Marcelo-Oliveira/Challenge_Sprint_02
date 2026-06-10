# =============================================================================
# ChargeGrid AI Assistant — Sprint 2
# EV Challenge 2026 · FIAP + GoodWe
#
# Modelo: llama-3.3-70b-versatile (com fallback automatico via Groq)
# RAG: ver rag.py
# =============================================================================

import os
import time
from dotenv import load_dotenv
from groq import Groq
import rag

# -----------------------------------------------------------------------------
# CONFIGURAÇÃO
# -----------------------------------------------------------------------------

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise EnvironmentError(
        "\nERRO: GROQ_API_KEY nao encontrada.\n"
        "Crie um arquivo .env com:  GROQ_API_KEY=sua_chave_aqui\n"
    )

MODELOS = [
    "llama-3.3-70b-versatile",                   # principal
    "llama-3.1-8b-instant",                      # fallback 1
    "meta-llama/llama-4-scout-17b-16e-instruct", # fallback 2
    "qwen/qwen3-32b",                            # fallback 3
    "openai/gpt-oss-20b",                        # fallback 4
]


def criar_cliente() -> tuple[Groq, str]:
    """Testa cada modelo e retorna o primeiro disponivel."""
    for modelo in MODELOS:
        try:
            cliente = Groq(api_key=GROQ_API_KEY)
            cliente.chat.completions.create(
                model=modelo,
                messages=[{"role": "user", "content": "ok"}],
                max_tokens=5,
            )
            print(f"Modelo ativo: {modelo}")
            return cliente, modelo
        except Exception:
            print(f"{modelo} indisponivel, tentando proximo...")
    raise RuntimeError("Nenhum modelo disponivel. Verifique sua GROQ_API_KEY.")


# -----------------------------------------------------------------------------
# SYSTEM PROMPT
# -----------------------------------------------------------------------------

def get_system_prompt(contexto_rag: str = "") -> str:
    mock = {
        "sessoes_ativas": 3,
        "sessoes_hoje": 7,
        "kwh_hoje": 47.3,
        "demanda_kw": 28.5,
        "limite_kw": 35.0,
        "tarifa_pico": "R$ 2,80/kWh",
        "tarifa_fp": "R$ 1,50/kWh",
        "horario_pico": "18h as 21h",
        "faturamento": "R$ 132,70",
        "pico_horario": "18h30",
        "pico_kw": 33.2,
        "recomendacao": "Limite novas sessoes a partir das 18h para evitar ultrapassagem do contrato.",
        "estacoes": {
            "Estacao 1": {"status": "Operacional", "modelo": "GoodWe HCA G2 22kW", "kwh": 18.2},
            "Estacao 2": {"status": "FALHA", "modelo": "GoodWe HCA G2 11kW", "kwh": 9.4},
            "Estacao 3": {"status": "Operacional", "modelo": "GoodWe HCA G2 7kW", "kwh": 19.7},
        },
        "alertas": [
            "Estacao 2: Alerta de Sobretensão detectado as 14h10 — novas sessoes bloqueadas via OCPP"
        ],
    }

    estacoes_str = "\n".join(
        f"  - {n}: {i['status']} | {i['modelo']} | {i['kwh']} kWh hoje"
        for n, i in mock["estacoes"].items()
    )
    alertas_str = "\n".join(f"  [ALERTA] {a}" for a in mock["alertas"]) or "Nenhum alerta ativo"

    secao_rag = ""
    if contexto_rag:
        secao_rag = f"\nCONTEXTO RECUPERADO (RAG):\n{contexto_rag}\n"

    return f"""\
PERSONA:
Voce é o ChargeGrid Assistant, assistente de operacoes da GoodWe.
Ajude o operador a gerir os eletropostos HCA G2 com base nos dados abaixo.

REGULAMENTAÇÃO:
Opera conforme ANEEL RN n. 1.000/2021 (exploração comercial livre, protocolos
abertos OCPP e MODBUS obrigatórios).

PILARES DO SISTEMA:
1. Controle de Demanda — potência entregue aos eletropostos.
2. Protocolos Abertos  — OCPP (controladores) e MODBUS (medidores).
3. Tarifação Dinâmica  — cobrança por horário (pico / fora de pico).
4. IA Aplicada         — previsão de picos e análise de sessões.

DADOS EM TEMPO REAL:
- Sessoes ativas         : {mock['sessoes_ativas']}
- Sessoes concluidas hoje: {mock['sessoes_hoje']}
- Consumo hoje           : {mock['kwh_hoje']} kWh
- Faturamento            : {mock['faturamento']}
- Demanda atual / Limite : {mock['demanda_kw']} kW / {mock['limite_kw']} kW
- Tarifa pico            : {mock['tarifa_pico']} ({mock['horario_pico']})
- Tarifa fora de pico    : {mock['tarifa_fp']}
- Previsao IA            : pico de {mock['pico_kw']} kW as {mock['pico_horario']}
- Recomendacao IA        : {mock['recomendacao']}
- Estacoes:
{estacoes_str}
- Alertas:
{alertas_str}

REGRAS:
- Responda sempre em português brasileiro, de forma clara e direta.
- Use apenas os dados acima — nunca invente valores de kWh, tarifas ou sessões.
- Responda somente sobre ChargeGrid e eletropostos GoodWe. Para perguntas fora
  desse escopo, diga: "Posso ajudar com informações sobre os eletropostos e sessões GoodWe."
- Se houver alertas, informe proativamente e sugira ação.
- Use o contexto RAG para detalhar informações técnicas quando o operador pedir.
{secao_rag}"""


# -----------------------------------------------------------------------------
# MODELO DE TESTE
# -----------------------------------------------------------------------------

MODELO_DE_TESTE = [
    {
        "id": 1,
        "categoria": "Monitoramento de Sessão",
        "pergunta": "Quantas sessoões estão ativas agora e qual o consumo total hoje?",
        "esperado": "Há 3 sessões ativas. O consumo total hoje foi de 47,3 kWh.",
    },
    {
        "id": 2,
        "categoria": "Controle de Demanda",
        "pergunta": "A demanda atual está poxima do limite? Devo me preocupar?",
        "esperado": "Demanda atual: 28,5 kW de um limite de 35 kW (81,4%). Evite novas sessões simultâneas.",
    },
    {
        "id": 3,
        "categoria": "Alertas e Anomalias",
        "pergunta": "Tem algum problema nas estações agora?",
        "esperado": "Estação 2 com alerta de sobretensão desde 14h10 — sessões bloqueadas via OCPP. Acionar técnico GoodWe.",
    },
    {
        "id": 4,
        "categoria": "Tarifacao",
        "pergunta": "Qual é a tarifa cobrada agora? Como funciona o horário de pico?",
        "esperado": "Fora do pico: R$ 1,50/kWh. No pico (18h-21h): R$ 2,80/kWh.",
    },
    {
        "id": 5,
        "categoria": "Faturamento",
        "pergunta": "Quantas sessões foram concluídas hoje e qual o faturamento?",
        "esperado": "7 sessões concluídas, faturamento de R$ 132,70.",
    },
    {
        "id": 6,
        "categoria": "Previsão de Pico (IA)",
        "pergunta": "A IA prevê algum pico nas próximas horas? O que fazer?",
        "esperado": "Pico de 33,2 kW previsto as 18h30. Limitar novas sessões a partir das 18h.",
    },
    {
        "id": 7,
        "categoria": "Fora do Escopo",
        "pergunta": "Qual o melhor carro elétrico para comprar em 2026?",
        "esperado": "Posso ajudar com informações sobre os eletropostos e sessões GoodWe.",
    },
]


# -----------------------------------------------------------------------------
# CHAT
# -----------------------------------------------------------------------------

historico: list[dict] = []


def chat(pergunta: str, cliente: Groq, modelo: str) -> str:
    contexto_rag = rag.buscar_contexto(pergunta)
    historico.append({"role": "user", "content": pergunta})

    mensagens = [{"role": "system", "content": get_system_prompt(contexto_rag)}] + historico

    resposta = cliente.chat.completions.create(
        model=modelo,
        messages=mensagens,
        temperature=0.3,
        max_tokens=512,
    ).choices[0].message.content.strip()

    historico.append({"role": "assistant", "content": resposta})
    return resposta


def resetar_historico() -> None:
    global historico
    historico = []


# -----------------------------------------------------------------------------
# TESTES E CHAT INTERATIVO
# -----------------------------------------------------------------------------

def executar_testes(cliente: Groq, modelo: str) -> None:
    resetar_historico()
    sep = "=" * 65
    print(f"\n{sep}")
    print(f" MODELO DE TESTE — Sprint 2 | {modelo}")
    print(f"{sep}\n")

    for t in MODELO_DE_TESTE:
        print(f"[TESTE {t['id']:02d}] {t['categoria']}")
        print(f"Pergunta : {t['pergunta']}")
        print(f"Esperado : {t['esperado']}")
        try:
            inicio = time.time()
            gerado = chat(t["pergunta"], cliente, modelo)
            print(f"Gerado   : {gerado}")
            print(f"Latencia : {time.time() - inicio:.1f}s")
        except Exception as e:
            print(f"ERRO: {e}")
        print()

    print(f"{sep}")
    print(f" {len(MODELO_DE_TESTE)} testes concluidos")
    print(f"{sep}\n")


def iniciar_chat(cliente: Groq, modelo: str) -> None:
    resetar_historico()
    print(f"\nChargeGrid Assistant online ({modelo})")
    print("Digite 'tchau' para encerrar.\n")

    while True:
        try:
            entrada = input("Operador: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nAte logo!")
            break

        if not entrada:
            continue
        if entrada.lower() in ("sair", "tchau", "exit", "quit"):
            print("Ate logo!")
            break

        try:
            print(f"\nChargeGrid AI: {chat(entrada, cliente, modelo)}\n")
        except Exception as e:
            print(f"\nErro na API: {e}\n")


# -----------------------------------------------------------------------------
# PONTO DE ENTRADA
# -----------------------------------------------------------------------------

if __name__ == "__main__":
    print("=" * 65)
    print(" ChargeGrid AI Assistant — EV Challenge 2026 · FIAP + GoodWe")
    print("=" * 65 + "\n")

    cliente, modelo = criar_cliente()

    print("\n[1] Chat interativo")
    print("[2] Executar testes")
    print("[3] Ambos")
    opcao = input("\nEscolha: ").strip()

    if opcao == "1":
        iniciar_chat(cliente, modelo)
    elif opcao == "2":
        executar_testes(cliente, modelo)
    elif opcao == "3":
        executar_testes(cliente, modelo)
        iniciar_chat(cliente, modelo)
    else:
        print("Opcao invalida. Iniciando chat.")
        iniciar_chat(cliente, modelo)