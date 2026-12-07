# Como contribuir com o Rumeia

Obrigado pelo interesse! Este repositório é o lar do **Rumeia** — clareza
de carreira e propósito para adultos de 25 a 35+ anos — e do seu
**IA Copiloto**, que usa a API do Grok (xAI).

## Por onde começar

1. Leia o [README.md](README.md) e o PRD em [docs/01-prd.md](docs/01-prd.md).
2. Veja o [roadmap](README.md#roadmap) e as issues abertas.
3. Para o Copiloto, o guia prático está em [copiloto/README.md](copiloto/README.md).

## Setup de desenvolvimento

```bash
git clone https://github.com/davidcavalcante15-ux/rumeia.git
cd rumeia/copiloto
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pip install -r requirements-dev.txt
cp .env.example .env   # edite e cole sua XAI_API_KEY (https://console.x.ai)
```

## Antes de abrir um PR

```bash
# 1. Compile tudo
python -m py_compile copiloto/*.py copiloto/tests/*.py

# 2. Rode os testes (não precisam de chave — o cliente Grok é mockado)
python -m pytest copiloto/tests/ -v
```

O CI (`.github/workflows/ci.yml`) roda os mesmos passos em todo push e
pull request para a `main`. Um PR com testes falhando não é mergeado.

## Regras do repositório

- **Tudo em pt-BR** — código, comentários, docs, mensagens de commit e PRs.
- **Nada inventado.** Não adicione parcerias, estatísticas, depoimentos,
  usuários, preços de terceiros ou resultados que não existam. Números de
  mercado e projeções vão sempre marcados como **ESTIMATIVA a validar**.
- **Nunca commite segredos.** O `.env` (com a `XAI_API_KEY`) já está no
  `.gitignore`. Se vazar uma chave por acidente, avise imediatamente para
  ela ser revogada em https://console.x.ai.
- **Respeite os guardrails da IA.** Os system prompts em
  `copiloto/prompts/` proíbem o Copiloto de inventar dados do usuário, de
  transformar sugestão em compromisso e de dar diagnóstico clínico. Qualquer
  mudança nesses prompts precisa manter essas proteções.
- **Testes para código novo.** Toda função nova no Copiloto ganha teste em
  `copiloto/tests/test_copiloto.py`, com o cliente Grok mockado — testes
  nunca fazem chamada real à API.
- **Commits pequenos e descritivos**, no formato: `verbo no imperativo:
  o que mudou` (ex.: `Adiciona CLI do Pós-Sessão`).

## Como propor uma mudança

1. Abra uma issue descrevendo o problema ou a ideia (o que, por que, e o
   que muda para o usuário).
2. Faça um fork, crie uma branch (`git checkout -b feat/minha-mudanca`) e
   implemente com testes.
3. Abra o pull request para a `main` descrevendo o que mudou e como testar.

Dúvidas? Abra uma issue — responderemos por lá.
