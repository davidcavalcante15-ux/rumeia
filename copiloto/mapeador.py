"""Mapeador de Travamento e Cenários — CLI interativo do IA Copiloto do Rumeia.

Conduz uma entrevista curta (até 8 perguntas adaptativas) e chama o Grok
com o system prompt de prompts/mapeador.md, imprimindo o mapa do travamento
+ 3 cenários em Markdown.

Uso:
    python3 mapeador.py

Requer XAI_API_KEY no .env (veja .env.example). Sem a chave, o script
falha com uma mensagem clara — não com traceback confuso.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from cliente_grok import chamar_grok  # noqa: E402

BASE = Path(__file__).resolve().parent
MAX_PERGUNTAS = 8

# Perguntas-padrão embutidas. O Grok adapta a ordem e a formulação ao que
# o usuário já respondeu; estas são a espinha dorsal da entrevista.
PERGUNTAS_PADRAO = [
    "O que está travado na sua carreira hoje, na prática? Me conta como isso aparece no seu dia a dia.",
    "Há quanto tempo você sente esse travamento? Teve algum momento em que ele começou ou piorou?",
    "O que você já tentou fazer para destravar? O que funcionou, mesmo que um pouco, e o que não funcionou?",
    "Se daqui a 90 dias as coisas estivessem andando bem, o que teria mudado concretamente na sua vida profissional?",
    "O que te impede de ir atrás disso hoje — dinheiro, tempo, medo, falta de clareza, outra coisa?",
    "Quanto de tempo e energia você consegue dedicar por semana para mudar essa situação, de forma realista?",
    "O que você NÃO quer que aconteça — o que seria inaceitável para você nessa mudança?",
    "Tem algo mais que eu deveria saber antes de montar o mapa do seu travamento?",
]


def carregar_prompt() -> str:
    return (BASE / "prompts" / "mapeador.md").read_text(encoding="utf-8")


def entrevistar() -> list[dict[str, str]]:
    """Faz a entrevista e devolve a lista de (pergunta, resposta)."""
    print("=" * 60)
    print("RUMEIA — Mapeador de Travamento e Cenários")
    print("=" * 60)
    print()
    print("Vou fazer algumas perguntas curtas para mapear o seu travamento.")
    print("Responda com calma; digite 'sair' a qualquer momento para encerrar.")
    print(f"(no máximo {MAX_PERGUNTAS} perguntas)")
    print()

    conversa: list[dict[str, str]] = []
    for i, pergunta in enumerate(PERGUNTAS_PADRAO, start=1):
        print(f"[{i}/{MAX_PERGUNTAS}] {pergunta}")
        try:
            resposta = input("Você: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nEntrevista encerrada.")
            break
        if resposta.lower() in {"sair", "exit", "quit"}:
            print("Entrevista encerrada.")
            break
        if not resposta:
            print("(sem resposta — seguindo para a próxima pergunta.)\n")
            continue
        conversa.append({"pergunta": pergunta, "resposta": resposta})
        print()
        if len(conversa) >= MAX_PERGUNTAS:
            break

    return conversa


def montar_contexto(conversa: list[dict[str, str]]) -> str:
    linhas = [
        "Abaixo está a entrevista com o usuário. Use SOMENTE o que ele disse.",
        "",
    ]
    for item in conversa:
        linhas.append(f"Pergunta: {item['pergunta']}")
        linhas.append(f"Resposta: {item['resposta']}")
        linhas.append("")
    linhas.append(
        "Gere agora o mapa do travamento + 3 cenários no formato Markdown "
        "definido no seu system prompt."
    )
    return "\n".join(linhas)


def main() -> int:
    conversa = entrevistar()
    if not conversa:
        print("Nenhuma resposta coletada. Nada para mapear — até a próxima.")
        return 0

    print("Gerando o mapa do travamento com o Grok... (aguarde)\n")
    try:
        resultado = chamar_grok(
            system=carregar_prompt(),
            user=montar_contexto(conversa),
            temperature=0.7,
        )
    except RuntimeError as erro:
        print(f"Não foi possível gerar o mapa:\n{erro}", file=sys.stderr)
        return 1

    print(resultado)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
