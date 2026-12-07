"""Simulador de Conversas Difíceis — CLI interativo do IA Copiloto do Rumeia.

Simula conversas difíceis do mundo profissional para o usuário treinar antes
da situação real: o Grok interpreta o outro lado (gestor, recrutador,
familiar), o usuário treina a fala dele, e o Grok devolve feedback concreto.

Como funciona:
1. Setup: cenário, quem é o outro lado, objetivo do usuário e dificuldade
   inicial (1 = receptivo, 5 = hostil).
2. Cena: o Grok fala como o outro lado, uma fala por vez; o usuário responde.
   A dificuldade sobe se o usuário se sair bem e desce se travar.
3. Feedback: digite "pausa" para receber o feedback no meio da cena, ou
   "sair" para encerrar (o feedback é gerado ao final, se houve cena).

Comandos durante a cena:
    pausa      — interrompe a cena e mostra o feedback; depois pergunta se
                 quer continuar ou encerrar
    sair       — encerra a cena (com feedback, se houve troca de falas)

Uso:
    python3 simulador.py

Requer XAI_API_KEY no .env (veja .env.example). Sem a chave, o script
falha com uma mensagem clara — não com traceback confuso.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from cliente_grok import chamar_grok  # noqa: E402

BASE = Path(__file__).resolve().parent

CENARIOS = {
    "1": "Negociação salarial",
    "2": "Transição de área",
    "3": "Entrevistas",
    "4": "Outro cenário",
}

MARCADOR_FEEDBACK = "--- fim da cena, feedback abaixo ---"


def carregar_prompt() -> str:
    return (BASE / "prompts" / "simulador.md").read_text(encoding="utf-8")


def montar_setup_texto(setup: dict) -> str:
    return (
        "Setup da simulação:\n"
        f"- Cenário: {setup.get('cenario', 'não informado')}\n"
        f"- Outro lado: {setup.get('outro_lado', 'não informado')}\n"
        f"- Objetivo do usuário: {setup.get('objetivo', 'não informado')}\n"
        f"- Dificuldade inicial: {setup.get('dificuldade', 'não informado')} "
        "(1 = receptivo, 5 = hostil)\n"
        f"- Contexto extra: {setup.get('contexto', 'não informado')}"
    )


def formatar_historico(historico: list[dict[str, str]]) -> str:
    """Formata a transcrição da cena até aqui, uma fala por linha."""
    linhas = []
    for fala in historico:
        linhas.append(f"{fala['rotulo']}: {fala['texto']}")
    return "\n".join(linhas)


def montar_contexto_turno(setup: dict, historico: list[dict[str, str]]) -> str:
    linhas = [
        montar_setup_texto(setup),
        "",
        "Transcrição da cena até aqui (vazia se a cena está começando):",
        formatar_historico(historico) if historico else "(cena começando agora)",
        "",
        "Responda agora como o outro lado, UMA fala apenas, no tom e com as "
        "objeções dessa pessoa. Não escreva o diálogo inteiro e não saia do "
        "personagem.",
    ]
    return "\n".join(linhas)


def proxima_fala(setup: dict, historico: list[dict[str, str]]) -> str:
    """Pede ao Grok a próxima fala do outro lado."""
    return chamar_grok(
        system=carregar_prompt(),
        user=montar_contexto_turno(setup, historico),
        temperature=0.8,
    )


def gerar_feedback(setup: dict, historico: list[dict[str, str]]) -> str:
    """Pede ao Grok o feedback da cena, no formato do system prompt."""
    contexto = "\n".join(
        [
            montar_setup_texto(setup),
            "",
            "Transcrição completa da cena:",
            formatar_historico(historico),
            "",
            MARCADOR_FEEDBACK,
            "Gere agora o feedback da simulação no formato Markdown definido "
            "no seu system prompt, citando falas reais do usuário.",
        ]
    )
    return chamar_grok(
        system=carregar_prompt(),
        user=contexto,
        temperature=0.5,
    )


def coletar_setup() -> dict:
    print("=" * 60)
    print("RUMEIA — Simulador de Conversas Difíceis")
    print("=" * 60)
    print()
    print("Escolha o cenário:")
    for numero, nome in CENARIOS.items():
        print(f"  {numero}. {nome}")
    print()
    try:
        escolha = input("Cenário (1-4): ").strip()
        cenario = CENARIOS.get(escolha, "Outro cenário")
        outro_lado = input("Quem é o outro lado? (ex.: meu gestor, um recrutador): ").strip()
        objetivo = input("Seu objetivo nesta conversa: ").strip()
        dificuldade = input("Dificuldade inicial (1 = receptivo, 5 = hostil): ").strip()
        contexto = input("Contexto extra — o que o outro lado precisa saber? ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\nSimulação encerrada.")
        return {}

    if not outro_lado or not objetivo:
        print("Sem o outro lado e o objetivo não dá para simular.")
        return {}
    try:
        dificuldade_n = int(dificuldade)
    except ValueError:
        dificuldade_n = 2
    dificuldade_n = max(1, min(5, dificuldade_n))

    return {
        "cenario": cenario,
        "outro_lado": outro_lado,
        "objetivo": objetivo,
        "dificuldade": dificuldade_n,
        "contexto": contexto or "não informado",
    }


def main() -> int:
    setup = coletar_setup()
    if not setup:
        return 0

    rotulo_outro = setup["outro_lado"]
    historico: list[dict[str, str]] = []

    print()
    print(f"Cena: {setup['cenario']} — você fala com {rotulo_outro}.")
    print('Digite "pausa" para feedback no meio da cena, "sair" para encerrar.')
    print()

    try:
        fala = proxima_fala(setup, historico)
    except RuntimeError as erro:
        print(f"Não foi possível iniciar a simulação:\n{erro}", file=sys.stderr)
        return 1
    print(f"{rotulo_outro}: {fala}\n")
    historico.append({"rotulo": rotulo_outro, "texto": fala})

    while True:
        try:
            resposta = input("Você: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nSimulação encerrada.")
            break
        if not resposta:
            continue
        comando = resposta.lower()
        if comando == "sair":
            break
        if comando in {"pausa", "feedback"}:
            print("\nGerando o feedback da cena... (aguarde)\n")
            try:
                print(gerar_feedback(setup, historico))
            except RuntimeError as erro:
                print(f"Não foi possível gerar o feedback:\n{erro}", file=sys.stderr)
                return 1
            print()
            try:
                seguir = input("Continuar a cena? (s = sim, qualquer outra tecla = encerrar): ").strip().lower()
            except (EOFError, KeyboardInterrupt):
                print("\nSimulação encerrada.")
                break
            if seguir != "s":
                break
            continue

        historico.append({"rotulo": "Você", "texto": resposta})
        print()
        try:
            fala = proxima_fala(setup, historico)
        except RuntimeError as erro:
            print(f"Não foi possível continuar a simulação:\n{erro}", file=sys.stderr)
            return 1
        print(f"{rotulo_outro}: {fala}\n")
        historico.append({"rotulo": rotulo_outro, "texto": fala})

    # Feedback de encerramento, se houve troca de falas.
    falas_usuario = [f for f in historico if f["rotulo"] == "Você"]
    if falas_usuario:
        print("\nGerando o feedback final da cena... (aguarde)\n")
        try:
            print(gerar_feedback(setup, historico))
        except RuntimeError as erro:
            print(f"Não foi possível gerar o feedback:\n{erro}", file=sys.stderr)
            return 1
    else:
        print("Nenhuma fala sua na cena — sem feedback a gerar.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
