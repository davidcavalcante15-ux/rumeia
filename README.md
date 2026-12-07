# Rumeia — career clarity and purpose

> 🌐 **Leia em português:** [README.pt-BR.md](README.pt-BR.md)

[![CI](https://github.com/davidcavalcante15-ux/rumeia/actions/workflows/ci.yml/badge.svg)](https://github.com/davidcavalcante15-ux/rumeia/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](copiloto/)

> **Find your direction. Restart with clarity.**
> *Encontre o rumo. Recomece com clareza.*

**Repository:** https://github.com/davidcavalcante15-ux/rumeia
**Application:** [Grok for Builders](https://grok.com/builders)
**Status:** complete specification + working AI Copilot with all 4 tools (see [copiloto/](copiloto/)), automated tests and CI on GitHub Actions

## Quickstart

```bash
git clone https://github.com/davidcavalcante15-ux/rumeia.git
cd rumeia/copiloto
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # edit it and paste your XAI_API_KEY (https://console.x.ai)
python demo.py         # runs the 4 tools with a fictional user
python -m pytest tests/ -v   # tests (no key needed — Grok is mocked)
```

Without an API key, the scripts fail with a clear error message
(not a confusing traceback). Details in [copiloto/README.md](copiloto/README.md).

## The pitch

Millions of adults around 30 feel professionally lost: stuck in their role,
unsure whether to switch fields, go back to school, or start over from
scratch — with nobody to help them organize that decision. **Rumeia** is a
career-clarity and purpose platform that combines an **AI Copilot** with
**human mentors and specialists**: the AI diagnoses the blockage, prepares
every session so each minute with the professional is surgical, and follows
up on daily execution; the human decides, challenges, and holds the user
accountable. Recurring subscription + marketplace of high-value sessions.
Audience: adults aged 25 to 35+ in a crisis of direction, stagnation, and
lack of purpose.

## Why Rumeia exists

I built this because I lived the problem.

I sold tech for 7 years. Then I got close to 30 and had no idea what came next. Switch fields? Go back to school? Start over from scratch? I asked around. Nobody had a straight answer — just "follow your passion" and a course to buy.

I'm not the only one. LinkedIn asked 6,014 people aged 25–33: [75% had been through a quarter-life crisis](https://news.linkedin.com/2017/11/new-linkedin-research-shows-75-percent-of-25-33-year-olds-have-e). 56% wanted advice but didn't know where to go. 43% wanted a mentor but didn't have the connections. And once the doubt shows up, people wait — 3.1 years on average before taking a concrete step ([Brenau, n=503](https://online.brenau.edu/resources/article/ai-proof-jobs-career-reset/)).

So I built the app I wished existed. Rumeia is 5 tabs around one loop — the **Plano Rumeia 90** (Diagnose → Focus → Weekly Sprints → Review) — and an AI Copilot with 4 tools that run on the Grok API: the Mapper finds your one bottleneck and draws 3 scenarios, the Preparer writes a 1-page dossier so your mentor's minutes count, Post-Session turns the call into max 5 commitments with owner, deadline and definition of done, and the Simulator lets you rehearse the hard conversations before they count.

**What it doesn't do:** it's not therapy. It won't pick your dream job for you. It tells you the next small step — and checks you did it.

## The problem

- At ~30, the career that once seemed right no longer fits — but switching fields feels like starting over from zero.
- Therapy helps emotionally, courses teach skills, coaching overpromises: nothing organizes the **career decision** with data, a plan, and follow-up.
- Sessions with expensive mentors are wasted without preparation: half an hour goes by just explaining the context.

## The solution

Five tabs, one central loop — the **Plano Rumeia 90** (Diagnosis → Focus → Weekly Sprints → Review):

| Tab | What it does |
| --- | --- |
| **Home — Clarity Hub** | Continuous AI diagnosis, restart tracks, Plano 90 summary, on-demand sessions |
| **Careers — Market X-Ray** | A living encyclopedia of careers: real day-to-day routine without romanticizing, salaries with source and date, required skills, AI impact, courses |
| **Mentors & Specialists** | Search filtered by field, challenge, and life moment; scheduled or on-demand sessions; mentors and psychologists with a clear ethical line between therapy and mentorship |
| **AI Copilot** | Blockage & Scenario Mapper; Pre-Session Preparer (dossier for the mentor); Post-Session (action plan); Difficult-Conversation Simulator |
| **Progress** | Clarity diary with pattern detection, weekly goals, small support groups by life stage — no social-network noise |

**Core concept — the "surgical session":** the AI prepares, the human executes. Before the call, the Copilot interviews the user and generates a 1-page dossier for the mentor; after it, it turns the session into an action plan with owner, deadline, and definition of done.

## AI Copilot — the 4 tools

The Copilot is the AI layer that drives the Plano Rumeia 90. Every tool
produces its output in Markdown. Details and commands in [copiloto/README.md](copiloto/README.md).

### 🗺️ Blockage & Scenario Mapper

A short interview (up to 8 adaptive questions) that returns the **blockage
map + 3 career scenarios**. It never states a cause as fact: it works with
hypotheses and a confidence level.

> **Example (demo, illustrative):** Rafael, 31, an administrative analyst
> stuck in the same role for 2 years, considering a move into data. He says
> he asks for new projects and never gets them, started a Python course and
> quit halfway for lack of time, and has 5h a week available. The Mapper
> uses those answers to draw the 3 possible scenarios.

### 📄 Pre-Session Preparer

Interviews the user before the call and generates a **dossier of at most
1 page** for the mentor to read before the session: context, goal,
background, hypotheses, key questions, what **not** to discuss, and time
per topic. It only uses what the user said — nothing is invented.

> **Example (demo, illustrative):** session goal — "Decide whether to move
> into data or stay and change from within, and leave with a 90-day plan";
> hypothesis — "Maybe the blockage is lack of visibility with the new
> manager, not lack of ability."

### ✅ Post-Session

Turns the session summary into an **action plan with at most 5
commitments**, each with an owner, a deadline, and a definition of done.
Nothing the mentor didn't say becomes a commitment: unconfirmed
suggestions go under "to confirm".

> **Example (demo, illustrative):** "Resume the Python course — Owner:
> Rafael; Deadline: 2 chapters a week; Definition of done: 2 chapters
> completed a week, with the exercises done."

### 🎭 Difficult-Conversation Simulator

Trains salary negotiation, career transitions, and interviews: Grok plays
the other side with **progressive difficulty (1–5)**, one line at a time,
and returns **feedback with an example of a better line**. Commands
`pausa` (mid-scene feedback) and `sair` (ends with final feedback).

> **Example (demo, illustrative):** a salary-negotiation scene with the
> manager — Rafael wants to ask for a new project and signal he wants to
> grow, without threatening to leave.

## Why Grok

Rumeia was designed around what only Grok delivers together:

- **Real-time data (X):** the Market X-Ray needs current salaries, openings, and trends — not a snapshot from 2 years ago.
- **Reasoning:** the Blockage Mapper works with hypotheses, scenarios, and "what would have to be true" — not with ready-made answers.
- **Voice:** the Difficult-Conversation Simulator and continuous diagnosis work better spoken than typed.
- **A single API:** text, code, image, video, and voice under one account — the Copilot uses a single provider, with a single usage pool.

The demo in [`copiloto/`](copiloto/) uses the Grok API (xAI, compatible with the OpenAI SDK, `base_url https://api.x.ai/v1`, default model `grok-4`).

## Business model

- **Recurring subscription:** Essencial R$29.90/month · Pro R$59.90/month · Imersão R$119.90/month — unlocks content, advanced AI, the X-Ray, and discounts/credits for sessions.
- **One-off high-ticket sessions:** R$250 to R$1,500+ with mentors and psychologists, scheduled or quick-fit.

Details, unit economics (marked as estimates), and metrics: [docs/01-prd.md](docs/01-prd.md) (in Portuguese).

## Architecture (overview)

The product is a closed loop — the **Plano Rumeia 90** — and the Copilot is
the AI layer that moves it: it diagnoses (Mapper), prepares (Preparer),
consolidates (Post-Session), and trains (Simulator). Everything goes through
a single thin Grok API client (`copiloto/cliente_grok.py`), with versioned
system prompts in `copiloto/prompts/` and guardrails that forbid the Copilot
from inventing user data. Technical details, data flow, and decisions in
[docs/06-arquitetura-tecnica.md](docs/06-arquitetura-tecnica.md) (in Portuguese).

## Repository map

```
rumeia/
├── README.md                      # this file (in English)
├── README.pt-BR.md                # Portuguese version
├── CONTRIBUTING.md                # how to contribute
├── LICENSE                        # MIT
├── .gitignore                     # never commit .env or venv
├── .github/workflows/ci.yml       # CI: py_compile + pytest (Python 3.12)
├── docs/                          # full specification (in Portuguese)
│   ├── 01-prd.md                  # Complete PRD: vision, personas, stories, pricing, metrics, risks, LGPD
│   ├── 02-arquitetura-informacao.md  # IA map, textual wireframes of the 15 screens, 9 flows, paywall
│   ├── 03-regras-ia.md           # Pre/post-session AI rules, dossier, guardrails, ethical triage, evaluation
│   ├── 04-mvp-validacao.md        # MVP scope, 6 experiments, user and mentor acquisition, 12 weeks
│   ├── 05-landing.md              # Complete landing-page copy (social proof to collect, no invented testimonials)
│   └── 06-arquitetura-tecnica.md  # Stack, data flow, Grok usage, tests, and security
└── copiloto/                      # Working AI Copilot (Grok API)
    ├── README.md                  # setup and commands
    ├── cliente_grok.py            # thin xAI API client
    ├── mapeador.py                # CLI: interview → blockage map + 3 scenarios
    ├── preparador.py              # CLI: answers → pre-session dossier (Markdown)
    ├── pos_sessao.py              # CLI: session summary → action plan (Markdown)
    ├── simulador.py               # CLI: interactive difficult-conversation simulator + feedback
    ├── demo.py                    # non-interactive demo (4 tools, fictional user)
    ├── tests/                     # 21 pytest tests (mocked Grok client, no network)
    ├── prompts/                   # system prompts: mapeador, preparador, pos_sessao, simulador
    ├── requirements.txt           # runtime (openai, python-dotenv)
    ├── requirements-dev.txt       # development (pytest)
    └── .env.example               # XAI_API_KEY (never commit the real .env)
```

## How to run the demo

Prerequisite: an xAI API key (get one at https://console.x.ai). Without it, the scripts show a clear error message — real calls can't be tested without a key.

```bash
cd copiloto
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # edit it and paste your XAI_API_KEY
python demo.py         # runs the 4 tools with a fictional user
python mapeador.py     # interactive Blockage Mapper interview
python preparador.py --respostas exemplo.json --saida dossie.md
python pos_sessao.py --resumo sessao.json --saida plano.md
python simulador.py    # interactive difficult-conversation simulator
```

## Demo output example (illustrative)

> ⚠️ **Illustrative example of the output format — this is not real Grok
> output.** The texts below show the *structure* the tools generate
> (with the fictional user Rafael, 31, an analyst stuck for 2 years).
> Real output varies on every API call. The example is in Portuguese,
> the demo's language.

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

The Mapper returns the blockage map + 3 scenarios; the Preparer, the
1-page dossier for the mentor; the Simulator, the scene and the feedback
with 1 better line per round — all in Markdown, in the same format.

## Roadmap

- [x] Complete specification (PRD, architecture, AI rules, MVP, landing).
- [x] Working AI Copilot: Mapper, Preparer, Post-Session, and Simulator with the Grok API.
- [x] Automated tests (pytest) + CI on GitHub Actions.
- [ ] Mobile app (screens in `docs/02`) — backend, mentor marketplace, payments.
- [ ] Market X-Ray with real-time Grok (X) data.
- [ ] Clarity diary with pattern detection.
- [ ] MVP launch (12 weeks, see `docs/04-mvp-validacao.md`).

## Status

- ✅ Complete specification (PRD, architecture, AI rules, MVP, landing).
- ✅ Working AI Copilot with all 4 tools (Mapper, Preparer, Post-Session, and Simulator) using the Grok API.
- ✅ 21 automated tests + CI (Python 3.12) on every push/PR to `main`.
- ⏳ To build: mobile app (screens in `docs/02`), backend, mentor marketplace, payments.
- 🔒 Repository rule: no market number, projection, or benchmark is presented as fact — everything is marked as an **ESTIMATE to be validated**. No partnership, credential, or testimonial was invented.

## Pending decisions

Before launch: exact benefit grid per plan, psychologists at launch or
later, and final prices. The name is decided: **Rumeia** (verified with
0 processes at INPI in an exact search, data through 01/12/2026).
Full list in [docs/01-prd.md](docs/01-prd.md) (§13 — Pending decisions).
