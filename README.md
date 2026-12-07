# Rumeia — clareza de carreira e propósito

> **Encontre o rumo. Recomece com clareza.**

**Repositório:** https://github.com/davidcavalcante15-ux/rumeia
**Candidatura:** [Grok for Builders](https://grok.com/builders)
**Status:** especificação completa + demonstração funcional do IA Copiloto (ver [copiloto/](copiloto/))

## O pitch

Milhões de adultos por volta dos 30 anos se sentem perdidos profissionalmente: estagnados no cargo, sem saber se trocam de área, se voltam a estudar ou se recomeçam do zero — e sem ninguém que organize essa decisão com eles. O **Rumeia** é uma plataforma de clareza de carreira e propósito que combina **IA Copiloto** com **mentores e especialistas humanos**: a IA diagnostica o travamento, prepara cada sessão para que cada minuto com o profissional seja cirúrgico e acompanha a execução diária; o humano decide, confronta e responsabiliza. Assinatura recorrente + marketplace de sessões de alto valor. Público: adultos de 25 a 35+ anos em crise de direção, estagnação e falta de propósito.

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

## Mapa do repositório

```
rumeia/
├── README.md                      # este arquivo
├── .gitignore                     # nunca commitar .env nem venv
├── docs/
│   ├── 01-prd.md                  # PRD completo: visão, personas, histórias, preços, métricas, riscos, LGPD
│   ├── 02-arquitetura-informacao.md  # Mapa de IA, wireframes textuais das 15 telas, 9 fluxos, paywall
│   ├── 03-regras-ia.md           # Regras da IA pré/pós-sessão, dossiê, guardrails, triagem ética, avaliação
│   ├── 04-mvp-validacao.md        # Escopo do MVP, 6 experimentos, aquisição de usuários e mentores, 12 semanas
│   └── 05-landing.md              # Copy completa da landing page (prova social a coletar, sem depoimentos inventados)
└── copiloto/                      # Demonstração funcional do IA Copiloto (API do Grok)
    ├── README.md                  # setup e comandos
    ├── cliente_grok.py            # cliente fino da API xAI
    ├── mapeador.py                # CLI: entrevista → mapa do travamento + 3 cenários
    ├── preparador.py              # CLI: respostas → dossiê pré-sessão (Markdown)
    ├── demo.py                    # demo não interativa com usuário fictício
    ├── prompts/                   # system prompts: mapeador, preparador, pos_sessao, simulador
    ├── requirements.txt
    └── .env.example               # XAI_API_KEY (nunca commitar o .env real)
```

## Como rodar a demonstração

Pré-requisito: uma chave da API xAI (obtenha em https://console.x.ai). Sem ela, os scripts exibem uma mensagem clara de erro — não é possível testar chamadas reais sem chave.

```bash
cd copiloto
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # edite e cole sua XAI_API_KEY
python demo.py         # roda Mapeador → Preparador com um usuário fictício
python mapeador.py     # entrevista interativa do Mapeador de Travamento
python preparador.py --respostas exemplo.json --saida dossie.md
```

## Status

- ✅ Especificação completa (PRD, arquitetura, regras de IA, MVP, landing).
- ✅ Demo funcional do Copiloto (Mapeador e Preparador com a API do Grok; prompts de Pós-Sessão e Simulador prontos, CLIs a implementar).
- ⏳ A implementar: app mobile (telas do `docs/02`), backend, marketplace de mentores, pagamentos.
- 🔒 Regra do repositório: nenhum número de mercado, projeção ou benchmark é apresentado como fato — tudo está marcado como **ESTIMATIVA a validar**. Nenhuma parceria, credencial ou depoimento foi inventado.

## Publicar no GitHub

O repositório ainda não existe no remoto — tudo está pronto localmente. Para publicar na conta **davidcavalcante15-ux** (perfil existe, mas estava vazio em 07/12/2026 — este será o primeiro repositório):

```bash
cd ~/workspace/rumeia
git init
git add .
git commit -m "Rumeia: especificação completa + demo do IA Copiloto (Grok API)"
git branch -M main
git remote add origin https://github.com/davidcavalcante15-ux/rumeia.git
git push -u origin main
```

Depois, no GitHub: crie o repositório `rumeia` (público) **antes** do push, e complete o perfil (nome, bio e foto) — um perfil vazio enfraquece a candidatura. O link do trabalho para o formulário do Grok for Builders é https://github.com/davidcavalcante15-ux/rumeia.

## Decisões pendentes

Antes de lançar: nome final (Rumeia ou alternativa), grade exata de benefícios por plano, psicólogos no lançamento ou depois, e preços finais. Lista completa em [docs/01-prd.md](docs/01-prd.md) (§13 — Decisões pendentes).
