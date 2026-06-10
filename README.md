# ChargeGrid AI Assistant

EV Challenge 2026 · FIAP + GoodWe — Sprint 2

---

## Estrutura do Repositorio

    chargegrid-assistant/
    ├── chatbot.py           # código principal do chatbot e suíte de testes
    ├── rag.py               # base de conhecimento e recuperação de contexto (RAG)
    ├── .env.example         # modelo do arquivo de variáveis de ambiente
    ├── requirements.txt     # dependências do projeto
    ├── resultados_testes.md # resultados documentados dos testes da Sprint 2
    └── README.md            # este arquivo

---

## Integrantes

| Nome                                        | RM     |
|---------------------------------------------|--------|
| Miguel Marcelo Alves Ramos de Oliveira      | 569467 |
| Felipe de Oliveira Doern                    | 568798 |
| Tom Stringasci Albuquerque Coelho de Morais | 568844 |
| Eric dos Santos Mendes da Silva             | 569528 |
| Ligia de Andrade Matheus                    | 568973 |

---

## Problema Abordado

A GoodWe fabrica eletropostos residenciais, mas o mercado comercial exige funcionalidades que esses equipamentos ainda não entregam de forma integrada:

- **Gerenciamento de demanda de potencia** — sem controle, varios carros carregando ao mesmo tempo podem ultrapassar o limite contratado com a distribuidora, gerando multas.
- **Cobrança das recargas** — em eletropostos comerciais (shoppings, estacionamentos, empresas), é preciso cobrar cada sessão com tarifas diferentes por horário.
- **Interface de gerenciamento** — o operador precisa de uma interface para acompanhar sessões, faturamento e alertas em tempo real.

---

## Proposta do Chatbot

O **ChargeGrid AI Assistant** é um chatbot de operações comerciais que funciona como assistente em tempo real para o operador de eletropostos GoodWe.

**Persona atendida:** Operador Comercial — responsável por monitorar as estações, controlar a demanda elétrica e acompanhar o faturamento.

**O que o chatbot faz:**
- Informa sessões ativas e consumo de energia do dia
- Avisa sobre alertas críticos (falhas, sobretensao) proativamente
- Mostra demanda atual vs. limite contratado
- Informa tarifas de pico e fora de pico (ANEEL RN n. 1.000/2021)
- Prevê picos de consumo via IA e recomenda ações preventivas
- Responde perguntas técnicas detalhadas usando RAG sobre protocolos, equipamentos e normas
- Recusa perguntas fora do escopo operacional

---

## Tecnologias Utilizadas

| Tecnologia                  | Funcao                             | Justificativa                                                  |
|-----------------------------|------------------------------------|----------------------------------------------------------------|
| **Python 3**                | Linguagem principal                | Ecossistema rico para IA e fácil prototipagem                  |
| **Groq API**                | Inferencia LLM                     | Gratuito, baixa latência, ideal para chatbots                  |
| **Llama 3.3 70B**           | Modelo principal                   | Open-source de alta qualidade, bom em PT-BR                    |
| **sentence-transformers**   | Embeddings para o módulo RAG       | Modelo multilingual leve e preciso para busca por similaridade |
| **NumPy**                   | Cálculo de similaridade de cosseno | Operações vetoriais eficientes sobre os embeddings             |
| **python-dotenv**           | Variáveis de ambiente              | Padrão de mercado — chave nunca exposta no codigo              |

---

## Como Executar

### Pre-requisitos

- Python 3.10 ou superior
- Conta gratuita no [Groq Console](https://console.groq.com) para obter a API Key

### 1. Clone o repositorio

```bash
git clone https://github.com/Miguel-Marcelo-Oliveira/Challenge_Sprint_02.git
cd chargegrid-assistant
```

### 2. Instale as dependencias

```bash
pip install -r requirements.txt
```

> Na primeira execução, o modelo de embeddings `paraphrase-multilingual-MiniLM-L12-v2`
> será baixado automaticamente (~400 MB).

### 3. Configure as variáveis de ambiente

Copie o arquivo de exemplo e preencha com sua chave:

```bash
cp .env.example .env
```

Edite o arquivo `.env`:

```
GROQ_API_KEY=sua_chave_aqui
```

**Nunca** faca commit do arquivo `.env`. Ele já está no `.gitignore`.

### 4. Execute o chatbot

```bash
python chatbot_de_teste.py
```

Ao iniciar, o sistema carrega o modulo RAG, testa automaticamente os modelos disponíveis e apresenta o menu:

```
[1] Iniciar chat interativo
[2] Executar modelo de testes
[3] Ambos (testes primeiro, depois chat)
```

---

## Exemplos de Uso

```
Operador: Quantas sessões estão ativas agora?

ChargeGrid AI: Há 3 sessões ativas no momento. O consumo total hoje
já atingiu 47,3 kWh. Atenção: a Estação 2 apresenta alerta de
sobretensão desde 14h10, com novas sessões bloqueadas via OCPP.
Recomendo acionar a equipe técnica GoodWe.
```

```
Operador: A IA prevê algum pico hoje?

ChargeGrid AI: Sim. A IA prevê um pico de 33,2 kW as 18h30, próximo
ao limite contratado de 35 kW. Recomendação: limite novas sessões a
partir das 18h para evitar ultrapassagem de contrato e multas da
distribuidora.
```

---

## Técnicas de IA Aplicadas (Sprint 2)

| Técnica                                  | Descrição                                                                                                                                                            |
|------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **RAG (Retrieval-Augmented Generation)** | Base de conhecimento técnico indexada por embeddings. Os documentos mais relevantes são recuperados por similaridade de cosseno e injetados no prompt a cada chamada |
| **System Prompt com contexto dinâmico**  | Dados operacionais em tempo real injetados a cada chamada                                                                                                            |
| **Histórico multi-turno**                | Todas as mensagens anteriores enviadas junto a cada nova chamada                                                                                                     |
| **Fallback automático de modelos**       | Se o modelo principal falhar, o sistema tenta os proximos da lista automaticamente                                                                                   |

---

## Os 4 Pilares do ChargeGrid Intelligence

1. **Controle de Demanda** — monitora potência atual vs limite contratado
2. **Protocolos Abertos** — OCPP (controladores) e MODBUS (medidores)
3. **Tarifação e Pagamento** — tarifas dinâmicas de pico e fora de pico
4. **IA Aplicada** — previsão de picos e recomendações preventivas

---

## Resultados dos Testes

Veja o arquivo [`resultados_testes.md`](./resultados_testes.md) para os 7 casos de teste executados na Sprint 2 com avaliação qualitativa.

---

## Variáveis de Ambiente

| Variavel        | Obrigatória | Descrição                                                                           |
|-----------------|-------------|-------------------------------------------------------------------------------------|
| `GROQ_API_KEY`  | Sim         | Chave de acesso a API Groq. Obtenha em [console.groq.com](https://console.groq.com) |

---

## Dependencias

```
groq==1.4.0
python-dotenv==1.2.2
numpy==2.4.6
sentence-transformers==5.5.1
```

Instale com:

```bash
pip install -r requirements.txt
```