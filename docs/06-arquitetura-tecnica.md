# Arquitetura técnica — Rumeia

> Documento de engenharia do repositório. O PRD (visão, personas, preços,
> métricas) está em [01-prd.md](01-prd.md); a arquitetura de informação e
> os wireframes, em [02-arquitetura-informacao.md](02-arquitetura-informacao.md);
> as regras da IA, em [03-regras-ia.md](03-regras-ia.md).

## 1. Visão geral

O Rumeia é uma plataforma de clareza de carreira e propósito (assinatura +
marketplace de sessões com mentores e psicólogos). O produto gira em torno
de um loop central — o **Plano Rumeia 90** (Diagnóstico → Foco → Sprints
semanais → Revisão) — e o **IA Copiloto** é a camada que move esse loop:
diagnostica, prepara, consolida e treina.

Hoje o repositório contém a especificação completa (docs 01–05) e o
Copiloto funcional em Python (CLI + demo). O app mobile, o backend e o
marketplace ainda serão implementados (ver roadmap no
[README.md](../README.md#roadmap)).

## 2. Stack atual

| Camada | Tecnologia | Por quê |
|---|---|---|
| Linguagem | Python 3.12 | Simples, legível, padrão para demos de IA |
| Cliente de IA | SDK OpenAI (`openai>=1.0`) com `base_url https://api.x.ai/v1` | A API do Grok é compatível com OpenAI; um só cliente serve texto e (no futuro) voz/imagem |
| Modelo | Grok (`grok-4`, configurável via `GROK_MODEL`) | Raciocínio para hipóteses/cenários + dados em tempo real do X para o Raio-X de Mercado |
| Configuração | `python-dotenv` + variáveis de ambiente | Chave fora do código; `.env` nunca commitado |
| Testes | pytest 9 | Testes sem rede (cliente Grok mockado) |
| CI | GitHub Actions (`.github/workflows/ci.yml`) | `py_compile` + pytest em todo push/PR para `main` |
| Versionamento | Git + GitHub, branch `main` | Trunk simples enquanto o time é de 1 pessoa |

## 3. Estrutura do Copiloto

```text
copiloto/
├── cliente_grok.py      # única porta de saída para a API do Grok
├── mapeador.py          # entrevista → mapa do travamento + 3 cenários
├── preparador.py        # respostas → dossiê pré-sessão (1 página)
├── pos_sessao.py        # resumo da sessão → plano de ação (máx. 5 compromissos)
├── simulador.py         # roleplay multi-turno + feedback
├── demo.py              # roda as 4 ferramentas com um usuário fictício
├── prompts/             # system prompts versionados (a "lógica de negócio" da IA)
│   ├── mapeador.md
│   ├── preparador.md
│   ├── pos_sessao.md
│   └── simulador.md
└── tests/               # pytest, com mock do cliente Grok
```

**Princípio:** nenhuma ferramenta fala com a API diretamente. Todas
chamam `cliente_grok.chamar_grok(system, user, temperature)`, que recebe
o system prompt (lido de `prompts/`) e o contexto do usuário (montado
pelas funções `montar_contexto*` de cada CLI). Isso deixa os prompts
auditáveis em Markdown e o comportamento testável sem rede.

## 4. Fluxo de dados (demo e CLIs)

```text
Usuário (terminal / arquivo JSON)
    │
    ├─► mapeador.py ─────┐
    ├─► preparador.py ───┤
    ├─► pos_sessao.py ───┤  montar_contexto*()  →  texto do usuário
    └─► simulador.py ────┘        (SÓ usa o que o usuário informou)
                                  │
                         cliente_grok.chamar_grok()
                                  │  system = prompts/*.md
                                  │  user   = contexto montado
                                  ▼
                    API do Grok (https://api.x.ai/v1)
                    modelo GROK_MODEL (padrão: grok-4)
                                  │
                                  ▼
                      Resposta em Markdown ──► terminal ou arquivo --saida
```

Dados do usuário **nunca** são persistidos pelos CLIs: entram pela
entrada padrão ou por arquivo JSON, vão para a API no corpo da chamada e
voltam como Markdown impresso ou salvo com `--saida`. Não há banco de
dados nesta fase.

### 4.1. Por ferramenta

| Ferramenta | Entrada | Saída | Temperatura | Chamadas |
|---|---|---|---|---|
| Mapeador | Entrevista interativa (até 8 perguntas) | Mapa + 3 cenários (Markdown) | 0.7 | 1 |
| Preparador | JSON ou interativo | Dossiê de 1 página (Markdown) | 0.5 | 1 |
| Pós-Sessão | Resumo .txt/.json ou interativo | Plano de ação, máx. 5 compromissos (Markdown) | 0.5 | 1 |
| Simulador | Setup + falas do usuário | 1 fala do outro lado por turno; feedback ao final/pausa | 0.8 (cena) / 0.5 (feedback) | N (uma por turno) |

## 5. Como o Grok é usado (por capacidade)

| Capacidade do Grok | Onde entra no Rumeia | Status |
|---|---|---|
| Texto / raciocínio | Mapeador (hipóteses e cenários), Preparador (síntese), Pós-Sessão (plano de ação) | ✅ Implementado |
| Roleplay multi-turno | Simulador (interpreta o outro lado, dificuldade progressiva) | ✅ Implementado |
| Dados em tempo real (X) | Raio-X de Mercado: salários, vagas e tendências atuais por profissão | ⏳ Planejado (docs/02) |
| Voz | Simulador falado e diagnóstico contínuo por voz | ⏳ Planejado |
| Imagem/vídeo | Materiais do Raio-X e da landing | ⏳ Planejado |

## 6. Guardrails (regras que o código impõe)

1. **Nada inventado:** as funções `montar_contexto*` só incluem o que o
   usuário informou; o que falta vira "não informado" ou "prazo a definir
   com o mentor". Os system prompts reforçam a mesma regra do lado do modelo.
2. **Sem diagnóstico clínico:** o Copiloto não diagnostica nem trata; a
   triagem ética (terapia × mentoria) está em
   [03-regras-ia.md](03-regras-ia.md).
3. **Sugestão ≠ compromisso:** no Pós-Sessão, o que o mentor sugeriu sem o
   usuário concordar vai para "a confirmar", nunca para os compromissos.
4. **Falha amigável:** sem `XAI_API_KEY` ou sem o SDK, os scripts saem com
   código 1 e uma mensagem clara — nunca com traceback confuso nem com
   chamada parcial à API.
5. **Chave fora do código:** a chave vive em `.env` (ignorado pelo git) ou
   em variável de ambiente; o repositório só versiona o `.env.example`.

## 7. Testes

- `copiloto/tests/test_copiloto.py` — 21 testes (pytest).
- O cliente Grok é **mockado** em todos os testes de comportamento; nenhum
  teste faz chamada de rede nem precisa de chave real.
- Cobertura: leitura de chave/modelo, erro sem chave, montagem de contexto
  (nunca inventa dados), CLIs com entrada/saída de arquivo, loop do
  Simulador (setup, transcrição, feedback) e o `demo.py` completo com as
  4 etapas.
- Rodar local: `python -m pytest copiloto/tests/ -v` (a partir de
  `copiloto/`, com `requirements-dev.txt` instalado).
- CI: `.github/workflows/ci.yml` roda `py_compile` + pytest em Python 3.12
  a cada push/PR para `main`.

## 8. Segurança

- **Segredos:** `XAI_API_KEY` só via ambiente/`.env`; `.env`, `*.pem`,
  `*.key` e venvs estão no `.gitignore`. Se uma chave vazar, revogue-a em
  https://console.x.ai e gere outra.
- **Dados pessoais:** os CLIs processam dados sensíveis (situação
  profissional, saúde emocional indireta). Nesta fase nada é persistido;
  quando houver backend, os dados passam a seguir a LGPD (consentimento,
  minimização, anonimização de exemplos) conforme
  [01-prd.md](01-prd.md) (§11 — Ética e LGPD).
- **Dependências:** `openai` e `python-dotenv` com versões mínimas
  (`>=1.0`); o CI instala sempre a partir de `requirements.txt`.

## 9. Decisões de arquitetura (registro)

| Decisão | Alternativa considerada | Motivo |
|---|---|---|
| SDK OpenAI + `base_url` xAI, em vez de SDK próprio da xAI | Cliente HTTP manual | Menos código, compatibilidade documentada da API do Grok com OpenAI |
| System prompts em Markdown versionado, não embutidos no código | Strings no `.py` | Prompts são "lógica de negócio" — ficam legíveis, revisáveis e testáveis |
| CLIs de terminal antes do app mobile | App primeiro | Valida o loop do Copiloto com a API real sem custo de desenvolvimento mobile |
| Import preguiçoso do SDK OpenAI dentro de `chamar_grok` | Import no topo | O módulo importa (e os testes rodam) mesmo sem o SDK instalado |
| Testes com mock, sem chave real | Testes de integração com a API | CI determinístico, gratuito e sem vazar chave |

## 10. Próximos passos técnicos

1. Backend (API + banco) para persistir diagnóstico, Plano 90 e planos de ação.
2. Raio-X de Mercado com dados em tempo real do Grok (X).
3. App mobile com as 15 telas de [02-arquitetura-informacao.md](02-arquitetura-informacao.md).
4. Diário de clareza com detecção de padrões (ver [03-regras-ia.md](03-regras-ia.md)).
5. Observabilidade: logs estruturados e métricas de qualidade das respostas (rubrica em [03-regras-ia.md](03-regras-ia.md)).
