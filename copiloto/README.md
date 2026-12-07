# IA Copiloto — Rumeia (demonstração)

Demonstração funcional do **IA Copiloto** do app **Rumeia**, usando a API do
Grok (xAI) através do SDK OpenAI (`base_url https://api.x.ai/v1`).

O Rumeia ajuda adultos de 25 a 35+ anos em crise de direção profissional a
recuperar clareza de carreira e propósito. O conceito do produto é a
**"sessão cirúrgica"**: a IA prepara, o humano executa.

Repositório do projeto: <https://github.com/davidcavalcante15-ux/rumeia>

> **Nota importante:** sem uma `XAI_API_KEY` válida não é possível testar
> chamadas reais à API do Grok. Os scripts falham nesse caso com uma mensagem
> clara de erro (não com traceback confuso). Nenhuma chamada real foi feita
> durante o desenvolvimento desta demo — não havia chave configurada.

## O que cada ferramenta faz

| Ferramenta | Arquivo | O que faz |
|---|---|---|
| **Mapeador de Travamento e Cenários** | `mapeador.py` + `prompts/mapeador.md` | Entrevista curta (até 8 perguntas adaptativas) e gera o mapa do travamento + 3 cenários. Nunca afirma causa como fato: hipóteses com grau de confiança. |
| **Preparador Pré-Sessão** | `preparador.py` + `prompts/preparador.md` | Gera o dossiê de no máximo 1 página para o mentor ler antes da sessão: contexto, objetivo, histórico, hipóteses, perguntas-chave, o que NÃO discutir e tempo por tópico. Só usa o que o usuário disse. |
| **Pós-Sessão** | `pos_sessao.py` + `prompts/pos_sessao.md` | Transforma o resumo da sessão em plano de ação: no máx. 5 compromissos, cada um com dono, prazo e critério de feito. Nada que o mentor não tenha dito vira compromisso; sugestões não confirmadas vão para "a confirmar". |
| **Simulador de Conversas Difíceis** | `simulador.py` + `prompts/simulador.md` | Simula negociação salarial, transição de área e entrevistas: o Grok interpreta o outro lado com dificuldade progressiva (1–5), uma fala por vez, e devolve feedback com exemplo de frase melhor. Comandos: `pausa` (feedback no meio) e `sair` (encerra com feedback final). |

O cliente de API é `cliente_grok.py`: lê `XAI_API_KEY` e `GROK_MODEL`
(padrão `grok-4`) do ambiente/`.env` e expõe `chamar_grok(system, user,
temperature)`.

## Setup

```bash
cd copiloto

# 1. Crie e ative um ambiente virtual
python3 -m venv .venv
source .venv/bin/activate

# 2. Instale as dependências
pip install -r requirements.txt

# 3. Configure a chave (obtenha em https://console.x.ai)
cp .env.example .env
# edite o .env e coloque sua chave em XAI_API_KEY
```

> **Nunca commite o arquivo `.env`.** Ele já está no `.gitignore` do
> repositório. O arquivo versionado é apenas o `.env.example`.

## Como rodar

### Demonstração (não interativa)

Roda as 4 ferramentas em sequência com um usuário fictício de exemplo
(31 anos, analista, estagnado há 2 anos, cogitando transição para dados):

```bash
python3 demo.py
```

Etapas: 1) Mapeador → 2) Preparador (dossiê) → 3) Pós-Sessão (plano de
ação) → 4) Simulador (2 falas roteirizadas + feedback).

### Mapeador (CLI interativo)

```bash
python3 mapeador.py
```

Responda às perguntas no terminal (digite `sair` para encerrar antes).
Ao final, o mapa do travamento + 3 cenários é impresso em Markdown.

### Preparador Pré-Sessão

Com arquivo JSON de respostas:

```bash
python3 preparador.py --respostas respostas.json
python3 preparador.py --respostas respostas.json --saida dossie.md
```

Exemplo de `respostas.json`:

```json
{
  "nome": "Ana",
  "contexto": "Analista há 6 anos, estagnada há 2...",
  "objetivo_sessao": "Decidir se migro para dados ou fico e mudo por dentro",
  "historico": "Já tentei um curso de Python; não concluí...",
  "hipoteses": "Talvez o travamento seja falta de clareza, não de capacidade.",
  "nao_discutir": "Não quero falar da minha família nesta sessão."
}
```

Ou em modo interativo (o script pergunta um campo por vez):

```bash
python3 preparador.py
```

### Pós-Sessão

Com arquivo de texto (resumo livre) ou JSON:

```bash
python3 pos_sessao.py --resumo resumo.txt
python3 pos_sessao.py --resumo sessao.json --saida plano.md
```

Exemplo de `sessao.json`:

```json
{
  "data_sessao": "2026-12-07",
  "objetivo_sessao": "Decidir se migro para dados ou fico e mudo por dentro",
  "resumo": "O mentor disse que a transição é viável, mas faltam base de Python e um projeto concreto. Combinamos retomar o curso, 2 capítulos por semana.",
  "notas": "5h/semana disponíveis. Medo de largar o salário estável.",
  "proxima_sessao": "não combinada"
}
```

Ou em modo interativo (o script pergunta um campo por vez):

```bash
python3 pos_sessao.py
```

### Simulador de Conversas Difíceis

```bash
python3 simulador.py
```

O script pergunta o cenário (1. Negociação salarial, 2. Transição de
área, 3. Entrevistas, 4. Outro cenário), quem é o outro lado, o objetivo
e a dificuldade inicial (1–5). Depois a cena roda uma fala por vez:
o Grok fala como o outro lado, você responde. Comandos durante a cena:
`pausa` (feedback no meio da cena) e `sair` (encerra com feedback final).

## Testes

A suíte de testes usa pytest e **não chama a API real do Grok**: o cliente
é substituído por um mock em todos os testes de comportamento.

```bash
pip install -r requirements-dev.txt
python -m pytest tests/ -v
```

Os testes cobrem: leitura de chave/modelo e erro sem chave (`cliente_grok`),
montagem de contexto (nunca inventa dados), CLIs com entrada/saída de
arquivo, o loop do Simulador (setup, transcrição, feedback) e o `demo.py`
completo (4 etapas) com Grok mockado.

## Sem chave de API

Sem `XAI_API_KEY` definida, qualquer script falha com esta mensagem clara:

```text
Não foi possível rodar a demonstração:
Falta a chave da API do Grok.
Defina XAI_API_KEY no .env — veja .env.example
(obtenha a chave em https://console.x.ai e copie .env.example para .env).
```

Para testar de verdade: crie a chave em <https://console.x.ai>, coloque-a no
`.env` e rode `python3 demo.py` novamente.

## Repositório

O projeto é <https://github.com/davidcavalcante15-ux/rumeia> (usuário
GitHub: `davidcavalcante15-ux`). A integração contínua (`.github/workflows/ci.yml`)
roda os testes em todo push e pull request para a branch `main`.

## Estrutura

```text
copiloto/
├── README.md
├── requirements.txt           # dependências de execução (openai, python-dotenv)
├── requirements-dev.txt       # dependências de desenvolvimento (pytest)
├── .env.example
├── cliente_grok.py      # cliente fino do Grok (SDK OpenAI + base_url xAI)
├── mapeador.py          # CLI interativo do Mapeador
├── preparador.py        # CLI do Preparador Pré-Sessão
├── pos_sessao.py        # CLI do Pós-Sessão (plano de ação)
├── simulador.py         # CLI interativo do Simulador de Conversas Difíceis
├── demo.py              # demonstração não interativa (4 ferramentas)
├── tests/
│   ├── conftest.py
│   └── test_copiloto.py # 21 testes (mock do cliente Grok, sem rede)
└── prompts/
    ├── mapeador.md
    ├── preparador.md
    ├── pos_sessao.md
    └── simulador.md
```
