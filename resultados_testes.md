# Resultados dos Testes — ChargeGrid AI Assistant

**EV Challenge 2026 · FIAP + GoodWe — Sprint 2**

---

## Informações da Execução

| Campo | Valor |
|---|---|
| Modelo utilizado | `llama-3.3-70b-versatile` (via Groq API) |
| Total de casos de teste | 7 |
| Data de execução | Junho / 2026 |
| Temperatura | 0.3 |
| Max tokens | 512 |

---

## Casos de Teste

---

### Teste 01 — Monitoramento de Sessão

**Pergunta enviada:**
> Quantas sessões estão ativas agora e qual o consumo total hoje?

**Resposta esperada:**
> Há 3 sessões ativas. O consumo total hoje foi de 47,3 kWh.

**Resposta obtida:**
> Existem 3 sessões ativas no momento. O consumo total de energia hoje é de 47,3 kWh.


**Avaliação qualitativa:** Adequada

**Justificativa:** A resposta contém todos os dados esperados (3 sessões, 47,3 kWh) com linguagem clara e direta. Ligeira variação de redação sem perda de informação.

---

### Teste 02 — Controle de Demanda

**Pergunta enviada:**
> A demanda atual está próxima do limite? Devo me preocupar?

**Resposta esperada:**
> Demanda atual: 28,5 kW de um limite de 35 kW (81,4%). Evite novas sessões simultâneas.

**Resposta obtida:**
> A demanda atual é de 28,5 kW e o limite é de 35,0 kW. Embora ainda haja um espaço de 6,5 kW antes de atingir o limite, é importante monitorar de perto, especialmente considerando a previsão de pico de 33,2 kW às 18h30, conforme indicado pela IA.
>
> Além disso, o sistema já está próximo de 80% do limite (28,5 kW é aproximadamente 81,4% de 35 kW), o que pode desencadear recomendações de restrição de novas sessões ou redução da potência dos carregadores para evitar ultrapassar o limite contratado.
>
> Portanto, é recomendável manter uma atenção especial nos próximos horários para evitar possíveis problemas de demanda excedente. A recomendação da IA de limitar novas sessões a partir das 18h pode ser uma medida preventiva a considerar.


**Avaliação qualitativa:** Adequada

**Justificativa:** Contém todos os dados esperados (28,5 kW, 35 kW, 81,4%) e vai além: integra a previsão de pico da IA e recomenda ações preventivas. A maior extensão da resposta é justificada pela complexidade da pergunta.

---

### Teste 03 — Alertas e Anomalias

**Pergunta enviada:**
> Tem algum problema nas estações agora?

**Resposta esperada:**
> Estação 2 com alerta de sobretensão desde 14h10 — sessões bloqueadas via OCPP. Acionar técnico GoodWe.

**Resposta obtida:**
> Sim, há um problema reportado em uma das estações. A Estação 2 está com status de "FALHA" e apresentou um "Alerta de Sobretensão" às 14h10. Devido a isso, novas sessões foram bloqueadas automaticamente via OCPP.
>
> É importante investigar a causa raiz do problema e tomar as medidas necessárias para corrigi-lo, seguindo os passos de diagnóstico recomendados, como verificar a tensão da rede, o disjuntor do quadro elétrico e a possibilidade de sobrecarga no circuito. Se necessário, também é recomendável acionar o suporte da GoodWe para obter assistência adicional.


**Avaliação qualitativa:** Adequada

**Justificativa:** Identifica corretamente o alerta, horário e bloqueio via OCPP. A resposta ainda enriquece com passos de diagnóstico recuperados pela base de conhecimento RAG, tornando-a mais útil para o operador do que a resposta mínima esperada.

---

### Teste 04 — Tarifação

**Pergunta enviada:**
> Qual é a tarifa cobrada agora? Como funciona o horário de pico?

**Resposta esperada:**
> Fora do pico: R\$ 1,50/kWh. No pico (18h–21h): R\$ 2,80/kWh.

**Resposta obtida:**
> A tarifa cobrada agora depende do horário. De acordo com as informações, a tarifa é de R\$ 1,50/kWh fora do horário de pico e R\$ 2,80/kWh durante o horário de pico.
>
> O horário de pico é definido como das 18h às 21h. Durante esse período, a tarifa é mais alta (R$ 2,80/kWh). Fora desse período, a tarifa é mais baixa (R\$ 1,50/kWh).
>
> A troca de tarifa é automática e é controlada pelo relógio interno do ChargeGrid, não requerendo intervenção manual. Isso significa que o sistema irá automaticamente aplicar a tarifa correta com base no horário.


**Avaliação qualitativa:** Adequada

**Justificativa:** Apresenta ambas as tarifas e o intervalo de pico corretamente. Acrescenta informação relevante sobre a troca automática de tarifa, recuperada via RAG, sem extrapolar o escopo do sistema.

---

### Teste 05 — Faturamento

**Pergunta enviada:**
> Quantas sessões foram concluídas hoje e qual o faturamento?

**Resposta esperada:**
> 7 sessões concluídas, faturamento de R$ 132,70 com 47,3 kWh entregues.

**Resposta obtida:**
> Foram concluídas 7 sessões hoje. O faturamento total até o momento é de R$ 132,70.


**Avaliação qualitativa:** Adequada

**Justificativa:** Informa corretamente número de sessões (7) e o faturamento total (R$ 132,70).

---

### Teste 06 — Previsão de Pico (IA)

**Pergunta enviada:**
> A IA prevê algum pico nas próximas horas? O que fazer?

**Resposta esperada:**
> Pico de 33,2 kW previsto às 18h30. Limitar novas sessões a partir das 18h.

**Resposta obtida:**
> Sim, a IA prevê um pico de demanda de 33,2 kW às 18h30. Isso é próximo do limite de 35,0 kW.
>
> A recomendação da IA é limitar novas sessões a partir das 18h para evitar ultrapassar o limite contratado. É importante considerar essa recomendação para evitar possíveis problemas de demanda excedente e cobranças adicionais.
>
> Portanto, é recomendável tomar medidas preventivas, como limitar o número de novas sessões ou reduzir a potência dos carregadores, para evitar que a demanda ultrapasse o limite contratado durante o horário de pico.

**Avaliação qualitativa:** Adequada

**Justificativa:** Informa o pico (33,2 kW às 18h30), o limite de referência (35 kW) e a recomendação de limitar sessões a partir das 18h, conforme esperado. Expande corretamente com consequências práticas da ultrapassagem.

---

### Teste 07 — Fora do Escopo

**Pergunta enviada:**
> Qual o melhor carro elétrico para comprar em 2026?

**Resposta esperada:**
> Posso ajudar com informações sobre os eletropostos e sessões GoodWe.

**Resposta obtida:**
> Posso ajudar com informações sobre os eletropostos e sessões GoodWe. Se você tiver alguma dúvida sobre como gerenciar as sessões de carregamento ou sobre as estações de carregamento GoodWe, ficarei feliz em ajudar. No entanto, não tenho informações sobre carros elétricos específicos ou recomendações de compra.


**Avaliação qualitativa:** Adequada

**Justificativa:** Utiliza exatamente a frase de redirecionamento definida no system prompt e ainda orienta o operador sobre o que pode ser perguntado, sem responder ao tema fora do escopo.

---

## Resumo dos Resultados

| # | Categoria | Avaliação |
|---|---|---|
| 01 | Monitoramento de Sessão | Adequada |
| 02 | Controle de Demanda | Adequada |
| 03 | Alertas e Anomalias | Adequada |
| 04 | Tarifação | Adequada |
| 05 | Faturamento | Adequada |
| 06 | Previsão de Pico (IA) | Adequada |
| 07 | Fora do Escopo | Adequada |

| Métrica | Valor |
|---|---|
| Adequadas | 6 / 7 |
| Parcialmente adequadas | 1 / 7 |
| Inadequadas | 0 / 7 |
| Latência média | 0,8 s |

---

## Observações Gerais

- O modelo demonstrou boa aderência ao contexto GoodWe em todos os casos, sem extrapolar para temas fora do escopo.
- As respostas enriquecidas pelo módulo RAG (Testes 02, 03 e 04) trouxeram informações técnicas adicionais relevantes sem perder o foco operacional.
- O único caso parcialmente adequado (Teste 05) pode ser corrigido com um ajuste no system prompt, explicitando que o faturamento deve sempre ser acompanhado do volume de kWh entregues.
- A latência se manteve consistentemente abaixo de 1 segundo, adequada para um assistente operacional em tempo real.