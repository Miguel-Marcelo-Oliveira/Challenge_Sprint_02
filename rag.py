# rag.py — base de conhecimento e recuperação de contexto para o ChargeGrid Assistant

import numpy as np
from sentence_transformers import SentenceTransformer

# -----------------------------------------------------------------------------
# BASE DE CONHECIMENTO
# Cada item é um trecho técnico sobre o sistema ChargeGrid / GoodWe HCA G2.
# O modelo de embeddings converte esses textos em vetores numéricos para que
# seja possível encontrar os mais relevantes para cada pergunta do operador.
# -----------------------------------------------------------------------------

BASE_CONHECIMENTO = [
    """Protocolo OCPP no ChargeGrid:
O OCPP (Open Charge Point Protocol) controla os eletropostos GoodWe HCA G2 remotamente.
Comandos disponiveis: RemoteStartTransaction (iniciar sessao), RemoteStopTransaction
(encerrar sessao), ChangeAvailability (bloquear/desbloquear conector) e Reset
(reiniciar equipamento). O bloqueio automático por falha usa ChangeAvailability
com status Inoperative. A reativação só deve ocorrer após corrigir a causa raiz.""",

    """Protocolo MODBUS no ChargeGrid:
O MODBUS comunica os medidores de energia com o ChargeGrid Intelligence.
Dados lidos em tempo real: tensão (V), corrente (A), potência ativa (kW) e
energia acumulada (kWh) por estação. Esses valores alimentam o controle de
demanda e disparam alertas de sobretensão ou sobrecorrente.
Opera via RS-485 ou TCP/IP dependendo do medidor instalado.""",

    """Resolucao Normativa ANEEL n. 1.000/2021:
Permite que qualquer pessoa física ou jurídica explore comercialmente recargas
de veículos elétricos no Brasil sem concessão especial. Os preços são livremente
negociados entre operador e usuário. Exige uso de protocolos abertos (OCPP e MODBUS)
para interoperabilidade entre equipamentos de fabricantes distintos. O operador e
responsável pela medição precisa e pelo faturamento transparente.""",

    """Tarifação dinamica no ChargeGrid:
O sistema cobra precos distintos por horario. No horário de pico (18h as 21h)
a tarifa e R$ 2,80/kWh. Fora do pico a tarifa e R$ 1,50/kWh, incentivando
recargas em horarios de menor demanda. A troca de tarifa é automática pelo
relógio interno do ChargeGrid, sem intervenção manual.""",

    """GoodWe HCA G2 22 kW — especificações:
Modelo de maior potência, indicado para uso comercial intensivo.
Entrada: trifásico 380 V / 400 V. Saída máxima: 32 A por conector.
Conector: Type 2 (IEC 62196-2). Comunicação: OCPP 1.6J via Wi-Fi ou Ethernet.
Medição integrada via MODBUS. Proteções: sobretensão, sobrecorrente, curto-circuito
e diferencial residual. Recarga de bateria 60 kWh: aproximadamente 3 a 4 horas.""",

    """GoodWe HCA G2 11 kW — especificações:
Modelo intermediário, indicado para estacionamentos e condomínios.
Entrada: trifásico 380 V / 400 V. Saída máxima: 16 A por conector.
Conector: Type 2 (IEC 62196-2). Comunicação: OCPP 1.6J via Wi-Fi ou Ethernet.
Medição integrada via MODBUS. Recarga de bateria 60 kWh: aproximadamente 6 a 7 horas.""",

    """GoodWe HCA G2 7 kW — especificacoes:
Modelo de entrada, indicado para uso residencial ou comercial leve.
Entrada: monofásico ou bifásico 220 V / 240 V. Saída máxima: 32 A.
Conector: Type 2 (IEC 62196-2). Comunicação: OCPP 1.6J via Wi-Fi.
Medição integrada via MODBUS. Menor contribuição para picos de demanda.
Recarga de bateria 60 kWh: aproximadamente 9 a 10 horas.""",

    """Controle de Demanda — Pilar 1 do ChargeGrid:
Monitora a potência total dos eletropostos para evitar ultrapassar o limite
contratado com a concessionária. Acima de 80% do limite, o sistema recomenda
restringir novas sessoes ou reduzir a potência dos carregadores via OCPP.
Ultrapassar o limite gera cobranca de demanda excedente na fatura de energia.
O limite padrão configurado e de 35 kW para o conjunto das estações.""",

    """Previsão de pico com IA — Pilar 4 do ChargeGrid:
O módulo de IA analisa histórico de sessões, padrão horário e demanda atual
para prever picos de consumo com até 60 minutos de antecedência. Quando há
risco de ultrapassagem do limite, gera uma recomendação automática ao operador.
Reduz o risco de cobranças de demanda excedente e melhora a eficiencia do posto.""",

    """Procedimento para alerta de sobretensão — GoodWe HCA G2:
O ChargeGrid bloqueia novas sessões automaticamente via OCPP ao detectar
sobretensão. Passos de diagnostico:
1. Verificar se a tensão da rede esta no nominal (220 V / 380 V, tolerancia +/- 10%).
2. Verificar o disjuntor do quadro elétrico dos eletropostos.
3. Verificar sobrecarga no circuito (varios eletropostos no mesmo ramal).
4. Se a tensão estiver normal, o problema é interno — acionar suporte GoodWe.
5. Não reativar a estação sem identificar e corrigir a causa raiz.""",
]

# -----------------------------------------------------------------------------
# CARREGAMENTO DO MODELO E PRÉ-COMPUTO DOS EMBEDDINGS
# Isso roda uma única vez quando o módulo é importado.
# Na primeira execução o modelo será baixado automaticamente (~400 MB).
# -----------------------------------------------------------------------------

print("Carregando modelo de embeddings RAG...")
_modelo = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
_embeddings = _modelo.encode(BASE_CONHECIMENTO, convert_to_numpy=True)
print(f"RAG pronto — {len(BASE_CONHECIMENTO)} documentos indexados.\n")


# -----------------------------------------------------------------------------
# FUNÇÃO DE BUSCA
# -----------------------------------------------------------------------------

def buscar_contexto(pergunta: str, top_k: int = 2) -> str:
    """Retorna os top_k documentos mais relevantes para a pergunta."""
    vetor_pergunta = _modelo.encode([pergunta], convert_to_numpy=True)

    # similaridade de cosseno: dot(A, B) / (||A|| * ||B||)
    sims = np.dot(_embeddings, vetor_pergunta.T).flatten()
    normas = np.linalg.norm(_embeddings, axis=1)
    norma_p = np.linalg.norm(vetor_pergunta)
    sims = sims / (normas * norma_p + 1e-8)

    indices = np.argsort(sims)[::-1][:top_k]
    return "\n\n---\n\n".join(BASE_CONHECIMENTO[i] for i in indices)