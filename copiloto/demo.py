"""Demonstração não interativa do IA Copiloto do Rumeia.

Usa respostas de exemplo embutidas (um usuário fictício) e roda em sequência:
    1. Mapeador de Travamento e Cenários
    2. Preparador Pré-Sessão (dossiê para o mentor)

Uso:
    python3 demo.py

Requer XAI_API_KEY no .env (veja .env.example). Sem a chave, o script
falha com uma mensagem clara — não com traceback confuso.

Nenhuma chamada real à API é feita sem chave configurada.
"""

from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from cliente_grok import chamar_grok  # noqa: E402
from mapeador import montar_contexto as montar_contexto_mapeador  # noqa: E402
from preparador import montar_contexto as montar_contexto_preparador  # noqa: E402

BASE = Path(__file__).resolve().parent

# ---------------------------------------------------------------------------
# Usuário fictício de exemplo (não é uma pessoa real)
# ---------------------------------------------------------------------------
USUARIO_EXEMPLO = {
    "nome": "Rafael (fictício)",
    "idade": 31,
    "cargo": "Analista administrativo",
    "situacao": "Estagnado há 2 anos no mesmo cargo e salário, "
    "cogitando transição para a área de dados.",
}

# Respostas de exemplo da entrevista do Mapeador (pergunta -> resposta).
ENTREVISTA_EXEMPLO: list[dict[str, str]] = [
    {
        "pergunta": "O que está travado na sua carreira hoje, na prática?",
        "resposta": "Estou há 2 anos no mesmo cargo, fazendo as mesmas tarefas. "
        "Peço projetos novos e não recebo. Sinto que estou ficando para trás.",
    },
    {
        "pergunta": "Há quanto tempo você sente esse travamento?",
        "resposta": "Há uns 2 anos, desde que meu antigo gestor saiu. "
        "O novo gestor não me conhece e não me dá espaço.",
    },
    {
        "pergunta": "O que você já tentou fazer para destravar?",
        "resposta": "Comecei um curso de Python e parei no meio por falta de tempo. "
        "Fiz uma entrevista para uma vaga de dados e não passei.",
    },
    {
        "pergunta": "Se daqui a 90 dias as coisas estivessem andando bem, o que teria mudado?",
        "resposta": "Estaria estudando dados com rotina, ou com um plano claro "
        "de transição, ou então com um projeto novo no trabalho atual.",
    },
    {
        "pergunta": "O que te impede de ir atrás disso hoje?",
        "resposta": "Falta de tempo — trabalho 9h por dia — e medo de largar "
        "um salário estável para recomeçar do zero aos 31 anos.",
    },
    {
        "pergunta": "Quanto tempo e energia você consegue dedicar por semana?",
        "resposta": "Umas 5 horas por semana, à noite e no sábado de manhã. "
        "Energia média: chego cansado do trabalho.",
    },
]


def carregar_prompt(nome: str) -> str:
    return (BASE / "prompts" / nome).read_text(encoding="utf-8")


def main() -> int:
    print("=" * 60)
    print("RUMEIA — Demonstração do IA Copiloto")
    print("=" * 60)
    print()
    print(
        f"Usuário de exemplo: {USUARIO_EXEMPLO['nome']}, "
        f"{USUARIO_EXEMPLO['idade']} anos, {USUARIO_EXEMPLO['cargo']} — "
        f"{USUARIO_EXEMPLO['situacao']}"
    )
    print()

    try:
        print("--- Etapa 1: Mapeador de Travamento e Cenários ---\n")
        mapa = chamar_grok(
            system=carregar_prompt("mapeador.md"),
            user=montar_contexto_mapeador(ENTREVISTA_EXEMPLO),
            temperature=0.7,
        )
        print(mapa)

        print("\n--- Etapa 2: Preparador Pré-Sessão (dossiê) ---\n")
        dados_dossie = {
            "nome": USUARIO_EXEMPLO["nome"],
            "contexto": USUARIO_EXEMPLO["situacao"]
            + " Travamento há 2 anos, desde a saída do antigo gestor.",
            "objetivo_sessao": "Decidir se migro para dados ou se fico e mudo "
            "por dentro — e sair com um plano de 90 dias.",
            "historico": "Curso de Python iniciado e interrompido; "
            "uma entrevista para vaga de dados sem aprovação.",
            "hipoteses": "Talvez o travamento seja falta de visibilidade com o "
            "novo gestor, não falta de capacidade.",
            "nao_discutir": "Não informado.",
        }
        # Reaproveita o contexto do preparador, com a data de hoje.
        contexto = montar_contexto_preparador(dados_dossie)
        dossie = chamar_grok(
            system=carregar_prompt("preparador.md"),
            user=contexto,
            temperature=0.5,
        )
        print(dossie)
    except RuntimeError as erro:
        # Erro esperado e amigável: sem chave ou sem SDK.
        print(f"Não foi possível rodar a demonstração:\n{erro}", file=sys.stderr)
        return 1

    print()
    print(f"Demonstração concluída em {date.today().isoformat()}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
