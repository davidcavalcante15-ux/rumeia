# Rumeia — clareza de carreira e propósito

> 🌐 **Read in English:** [README.md](README.md)

[![CI](https://github.com/davidcavalcante15-ux/rumeia/actions/workflows/ci.yml/badge.svg)](https://github.com/davidcavalcante15-ux/rumeia/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](copiloto/)

> **Encontre o rumo. Recomece com clareza.**
> *Find your direction. Restart with clarity.*

**Repositório:** https://github.com/davidcavalcante15-ux/rumeia
**Candidatura:** [Grok for Builders](https://grok.com/builders)
**Status:** especificação completa + IA Copiloto funcional com as 4 ferramentas (ver [copiloto/](copiloto/)), testes automatizados e CI no GitHub Actions

## Quickstart

```bash
git clone https://github.com/davidcavalcante15-ux/rumeia.git
cd rumeia/copiloto
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # edite e cole sua XAI_API_KEY (https://console.x.ai)
python demo.py         # roda as 4 ferramentas com um usuário fictício
python -m pytest tests/ -v   # testes (não precisam de chave — Grok é mockado)
```

Sem chave de API, os scripts falham com uma mensagem clara de erro
(não com traceback confuso). Detalhes em [copiloto/README.md](copiloto/README.md).

## O pitch

Milhões de adultos por volta dos 30 anos se sentem perdidos profissionalmente: estagnados no cargo, sem saber se trocam de área, se voltam a estudar ou se recomeçam do zero — e sem ninguém que organize essa decisão com eles. O **Rumeia** é uma plataforma de clareza de carreira e propósito que combina **IA Copiloto** com **mentores e especialistas humanos**: a IA diagnostica o travamento, prepara cada sessão para que cada minuto com o profissional seja cirúrgico e acompanha a execução diária; o humano decide, confronta e responsabiliza. Assinatura recorrente + marketplace de sessões de alto valor. Público: adultos de 25 a 35+ anos em crise de direção, estagnação e falta de propósito.

## Por que o Rumeia existe

Eu construí isso porque eu vivi o problema.

Vendi tecnologia por 7 anos. Aí cheguei perto dos 30 sem saber o que vinha depois. Trocar de área? Voltar a estudar? Recomeçar do zero? Perguntei por aí. Ninguém tinha uma resposta direta — só "siga sua paixão" e um curso para comprar.

E não sou só eu. O LinkedIn perguntou a 6.014 pessoas de 25 a 33 anos: [75% já tinham passado por uma crise de um quarto de vida](https://news.linkedin.com/2017/11/new-linkedin-research-shows-75-percent-of-25-33-year-olds-have-e). 56% queriam conselhos, mas não sabiam onde procurar. 43% queriam um mentor, mas não tinham os contatos. E quando a dúvida aparece, as pessoas esperam — 3,1 anos em média até dar um passo concreto ([Brenau, n=503](https://online.brenau.edu/resources/article/ai-proof-jobs-career-reset/)).

Então construí o aplicativo que eu queria ter encontrado. O Rumeia são 5 abas em torno de um loop — o **Plano Rumeia 90** (Diagnóstico → Foco → Sprints semanais → Revisão) — e um IA Copiloto com 4 ferramentas rodando na API do Grok: o Mapeador encontra o seu único gargalo e desenha 3 cenários, o Preparador escreve um dossiê de 1 página para os minutos do mentor valerem, o Pós-Sessão transforma a conversa em no máximo 5 compromissos com dono, prazo e critério de feito, e o Simulador deixa você ensaiar as conversas difíceis antes que elas contem.

**O que ele não faz:** não é terapia. Não vai escolher o emprego dos seus sonhos por você. Ele te diz o próximo pequeno passo — e confere se você deu.

## O problema

- Aos ~30 anos, a carreira que parecia certa já não cabe — mas trocar de área parece recomeçar do zero.
- Terapia ajuda no emocional, cursos ensinam habilidades, coaching promete demais: nada organiza a **decisão** de carreira com dados, plano e acompanhamento.
- Sessões com mentores caros são desperdiçadas sem preparação: meia hora se vai só explicando o contexto.

## A solução

Cinco abas, um loop central — o **Plano Rumeia 90** (Diagnóstico → Foco → Sprints semanais → Revisão):

| Aba | O que faz |
| --- | --- |
| **Início — Hub de Clareza** | Diagnóstico contínuo com IA, trilhas de recomeço, resumo do Plano 90, sessões sob demanda |
| **Profissões — Raio-X de Mercado** | Enciclopédia viva de profissões: rotina real sem romantização, salários com fonte e data, habilidades, impacto da IA, cursos |
| **Mentores & Especialistas** | Busca filtrada por área, desafio e momento de vida; agendamento ou sob demanda; mentores e psicólogos com separação ética clara entre terapia e mentoria |
| **IA Copiloto** | Mapeador de Travamento e Cenários; Preparador Pré-Sessão (dossiê para o mentor); Pós-Sessão (plano de ação); Simulador de conversas difíceis |
| **Evolução** | Diário de clareza com detecção de padrões, metas semanais, grupos pequenos de apoio por fase de vida — sem ruído de rede social |

**Conceito central — a "sessão cirúrgica":** a IA prepara, o humano executa. Antes da chamada, o Copiloto entrevista o usuário e gera um dossiê de 1 página para o mentor; depois, transforma a sessão em um plano de ação com dono, prazo e critério de feito.

## IA Copiloto — as 4 ferramentas

O Copiloto é a camada de IA que move o Plano Rumeia 90. Cada ferramenta
gera sua saída em Markdown. Detalhes e comandos em [copiloto/README.md](copiloto/README.md).

### 🗺️ Mapeador de Travamento e Cenários

Entrevista curta (até 8 perguntas adaptativas) e devolve o **mapa do
travamento + 3 cenários de carreira**. Nunca afirma causa como fato:
trabalha com hipóteses e grau de confiança.

> **Exemplo (demo, ilustrativo):** Rafael, 31 anos, analista administrativo
> estagnado há 2 anos, cogitando migrar para dados. Ele conta que pede
> projetos novos e não recebe, que começou um curso de Python e parou por
> falta de tempo, e que tem 5h por semana. O Mapeador usa essas respostas
> para desenhar os 3 cenários possíveis.

### 📄 Preparador Pré-Sessão

Entrevista o usuário antes da chamada e gera um **dossiê de no máximo
1 página** para o mentor ler antes da sessão: contexto, objetivo,
histórico, hipóteses, perguntas-chave, o que **não** discutir e tempo por
tópico. Só usa o que o usuário disse — nada é inventado.

> **Exemplo (demo, ilustrativo):** objetivo da sessão — "Decidir se migro
> para dados ou fico e mudo por dentro, e sair com um plano de 90 dias";
> hipótese — "Talvez o travamento seja falta de visibilidade com o novo
> gestor, não falta de capacidade."

### ✅ Pós-Sessão

Transforma o resumo da sessão em **plano de ação com no máximo 5
compromissos**, cada um com dono, prazo e critério de feito. Nada que o
mentor não tenha dito vira compromisso: sugestões não confirmadas vão para
"a confirmar".

> **Exemplo (demo, ilustrativo):** "Retomar o curso de Python — Dono:
> Rafael; Prazo: 2 capítulos por semana; Critério de feito: 2 capítulos
> concluídos por semana, com exercícios feitos."

### 🎭 Simulador de Conversas Difíceis

Treina negociação salarial, transição de área e entrevistas: o Grok
interpreta o outro lado com **dificuldade progressiva (1–5)**, uma fala
por vez, e devolve **feedback com exemplo de frase melhor**. Comandos
`pausa` (feedback no meio) e `sair` (encerra com feedback final).

> **Exemplo (demo, ilustrativo):** cena de negociação salarial com o
> gestor — Rafael quer pedir um projeto novo e sinalizar que quer crescer,
> sem ameaçar sair.

## Por que Grok

O Rumeia foi desenhado em cima do que só o Grok entrega junto:

- **Dados em tempo real (X):** o Raio-X de Mercado precisa de salários, vagas e tendências atuais — não de um retrato de 2 anos atrás.
- **Raciocínio:** o Mapeador de Travamento trabalha com hipóteses, cenários e "o que precisa ser verdade" — não com respostas prontas.
- **Voz:** o Simulador de conversas difíceis e o diagnóstico contínuo funcionam melhor falados do que digitados.
- **API única:** texto, código, imagem, vídeo e voz sob a mesma conta — o Copiloto usa um só provedor, com um só pool de uso.

A demonstração em [`copiloto/`](copiloto/) usa a API do Grok (xAI, compatível com o SDK OpenAI, `base_url https://api.x.ai/v1`, modelo padrão `grok-4`).

## Modelo de negócio

- **Assinatura recorrente:** Essencial R$ 29,90/mês · Pro R$ 59,90/mês · Imersão R$ 119,90/mês — libera conteúdo, IA avançada, Raio-X e descontos/créditos para sessões.
- **Sessões avulsas de alto ticket:** R$ 250 a R$ 1.500+ com mentores e psicólogos, com agendamento ou encaixe rápido.

Detalhes, economia unitária (marcada como estimativa) e métricas: [docs/01-prd.md](docs/01-prd.md).

## Arquitetura (visão geral)

O produto é um loop fechado — o **Plano Rumeia 90** — e o Copiloto é a
camada de IA que o move: diagnostica (Mapeador), prepara (Preparador),
consolida (Pós-Sessão) e treina (Simulador). Tudo passa por um único
cliente fino da API do Grok (`copiloto/cliente_grok.py`), com system
prompts versionados em `copiloto/prompts/` e guardrails que proíbem o
Copiloto de inventar dados do usuário. Detalhes técnicos, fluxo de dados
e decisões em [docs/06-arquitetura-tecnica.md](docs/06-arquitetura-tecnica.md).

## Mapa do repositório

```
rumeia/
├── README.md                      # versão em inglês
├── README.pt-BR.md                # este arquivo
├── CONTRIBUTING.md                # como contribuir
├── LICENSE                        # MIT
├── .gitignore                     # nunca commitar .env nem venv
├── .github/workflows/ci.yml       # CI: py_compile + pytest (Python 3.12)
├── docs/
│   ├── 01-prd.md                  # PRD completo: visão, personas, histórias, preços, métricas, riscos, LGPD
│   ├── 02-arquitetura-informacao.md  # Mapa de IA, wireframes textuais das 15 telas, 9 fluxos, paywall
│   ├── 03-regras-ia.md           # Regras da IA pré/pós-sessão, dossiê, guardrails, triagem ética, avaliação
│   ├── 04-mvp-validacao.md        # Escopo do MVP, 6 experimentos, aquisição de usuários e mentores, 12 semanas
│   ├── 05-landing.md              # Copy completa da landing page (prova social a coletar, sem depoimentos inventados)
│   └── 06-arquitetura-tecnica.md  # Stack, fluxo de dados, uso do Grok, testes e segurança
└── copiloto/                      # IA Copiloto funcional (API do Grok)
    ├── README.md                  # setup e comandos
    ├── cliente_grok.py            # cliente fino da API xAI
    ├── mapeador.py                # CLI: entrevista → mapa do travamento + 3 cenários
    ├── preparador.py              # CLI: respostas → dossiê pré-sessão (Markdown)
    ├── pos_sessao.py              # CLI: resumo da sessão → plano de ação (Markdown)
    ├── simulador.py               # CLI interativo: simula conversas difíceis + feedback
    ├── demo.py                    # demo não interativa (4 ferramentas, usuário fictício)
    ├── tests/                     # 21 testes pytest (mock do cliente Grok, sem rede)
    ├── prompts/                   # system prompts: mapeador, preparador, pos_sessao, simulador
    ├── requirements.txt           # execução (openai, python-dotenv)
    ├── requirements-dev.txt       # desenvolvimento (pytest)
    └── .env.example               # XAI_API_KEY (nunca commitar o .env real)
```

## Como rodar a demonstração

Pré-requisito: uma chave da API xAI (obtenha em https://console.x.ai). Sem ela, os scripts exibem uma mensagem clara de erro — não é possível testar chamadas reais sem chave.

```bash
cd copiloto
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # edite e cole sua XAI_API_KEY
python demo.py         # roda as 4 ferramentas com um usuário fictício
python mapeador.py     # entrevista interativa do Mapeador de Travamento
python preparador.py --respostas exemplo.json --saida dossie.md
python pos_sessao.py --resumo sessao.json --saida plano.md
python simulador.py    # simulação interativa de conversas difíceis
```

## Exemplo de saída do demo (ilustrativo)

> ⚠️ **Exemplo ilustrativo do formato de saída — não é uma saída real do
> Grok.** Os textos abaixo mostram a *estrutura* que as ferramentas geram
> (com o usuário fictício Rafael, 31 anos, analista estagnado há 2 anos).
> A saída real varia a cada chamada à API.

```markdown
# Plano de Ação — Pós-Sessão Rumeia

**Data da sessão:** 2026-12-07
**Objetivo da sessão (recap):** Decidir se migro para dados ou fico e mudo por dentro.

## Compromissos (máx. 5)

### 1. Retomar o curso de Python
- **Dono:** Rafael
- **Prazo:** 2 capítulos por semana, revisão na próxima sessão
- **Critério de feito:** 2 capítulos concluídos por semana, com exercícios feitos
- **Origem:** combinado na sessão com o mentor

## Sugestões do mentor — a confirmar
- Procurar vagas juniores de dados já neste mês

## Próxima sessão
**Quando:** não combinada
**Pauta sugerida:** revisar o avanço no curso e o projeto com dados do trabalho atual
```

O Mapeador devolve o mapa do travamento + 3 cenários; o Preparador, o
dossiê de 1 página para o mentor; o Simulador, a cena e o feedback com
1 frase melhor por rodada — todos em Markdown, no mesmo padrão.

## Roadmap

- [x] Especificação completa (PRD, arquitetura, regras de IA, MVP, landing).
- [x] IA Copiloto funcional: Mapeador, Preparador, Pós-Sessão e Simulador com a API do Grok.
- [x] Testes automatizados (pytest) + CI no GitHub Actions.
- [ ] App mobile (telas do `docs/02`) — backend, marketplace de mentores, pagamentos.
- [ ] Raio-X de Mercado com dados em tempo real do Grok (X).
- [ ] Diário de clareza com detecção de padrões.
- [ ] Lançamento do MVP (12 semanas, ver `docs/04-mvp-validacao.md`).

## Status

- ✅ Especificação completa (PRD, arquitetura, regras de IA, MVP, landing).
- ✅ IA Copiloto funcional com as 4 ferramentas (Mapeador, Preparador, Pós-Sessão e Simulador) usando a API do Grok.
- ✅ 21 testes automatizados + CI (Python 3.12) em todo push/PR para `main`.
- ⏳ A implementar: app mobile (telas do `docs/02`), backend, marketplace de mentores, pagamentos.
- 🔒 Regra do repositório: nenhum número de mercado, projeção ou benchmark é apresentado como fato — tudo está marcado como **ESTIMATIVA a validar**. Nenhuma parceria, credencial ou depoimento foi inventado.

## Decisões pendentes

Antes de lançar: grade exata de benefícios por plano, psicólogos no
lançamento ou depois, e preços finais. O nome está decidido: **Rumeia**
(verificado com 0 processos no INPI em busca exata, dados até 01/12/2026).
Lista completa em [docs/01-prd.md](docs/01-prd.md) (§13 — Decisões pendentes).
