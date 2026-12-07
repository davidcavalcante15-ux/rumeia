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
| **Pós-Sessão** | `prompts/pos_sessao.md` | (System prompt pronto; CLI a implementar) Transforma o resumo da sessão em plano de ação: no máx. 5 compromissos, cada um com dono, prazo e critério de feito. Nada que o mentor não tenha dito vira compromisso. |
| **Simulador de Conversas Difíceis** | `prompts/simulador.md` | (System prompt pronto; CLI a implementar) Simula negociação salarial, transição de área e entrevistas, com dificuldade progressiva e feedback com exemplo de frase melhor. |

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

Roda Mapeador + Preparador em sequência com um usuário fictício de exemplo
(31 anos, analista, estagnado há 2 anos, cogitando transição para dados):

```bash
python3 demo.py
```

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

## Publicação (quando quiser subir ao GitHub)

O repositório previsto é <https://github.com/davidcavalcante15-ux/rumeia>
(usuário GitHub: `davidcavalcante15-ux`). Nada foi publicado a partir desta
demo — os passos abaixo são apenas o roteiro para quando o David decidir subir:

```bash
cd ~/workspace/rumeia
git init                                   # se ainda não for um repo
git remote add origin https://github.com/davidcavalcante15-ux/rumeia.git
git add copiloto
git status                                 # confira: .env NÃO pode aparecer aqui
git commit -m "Demo do IA Copiloto (Grok)"
git push -u origin main
```

## Estrutura

```text
copiloto/
├── README.md
├── requirements.txt
├── .env.example
├── cliente_grok.py      # cliente fino do Grok (SDK OpenAI + base_url xAI)
├── mapeador.py          # CLI interativo do Mapeador
├── preparador.py        # CLI do Preparador Pré-Sessão
├── demo.py              # demonstração não interativa (Mapeador + Preparador)
└── prompts/
    ├── mapeador.md
    ├── preparador.md
    ├── pos_sessao.md
    └── simulador.md
```
