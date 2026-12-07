"""Preparador Pré-Sessão — CLI do IA Copiloto do Rumeia.

Recebe as respostas do usuário (via arquivo JSON ou modo interativo simples)
e gera o dossiê pré-sessão em Markdown usando prompts/preparador.md.

Uso:
    # Com arquivo JSON:
    python3 preparador.py --respostas respostas.json
    python3 preparador.py --respostas respostas.json --saida dossie.md

    # Modo interativo (perguntas simples no terminal):
    python3 preparador.py

O arquivo JSON deve ser um objeto com as chaves que você tiver, por exemplo:
    {
      "nome": "Ana",
      "contexto": "Analista há 6 anos, estagnada há 2...",
      "objetivo_sessao": "Decidir se migro para dados ou fico e mudo por dentro",
      "historico": "Já tentei um curso de Python; não concluí...",
      "hipoteses": "Talvez o travamento seja falta de clareza, não de capacidade.",
      "nao_discutir": "Não quero falar da minha família nesta sessão."
    }
Chaves ausentes viram "não informado" — o dossiê nunca inventa informação.

Requer XAI_API_KEY no .env (veja .env.example). Sem a chave, o script
falha com uma mensagem clara — não com traceback confuso.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from cliente_grok import chamar_grok  # noqa: E402

BASE = Path(__file__).resolve().parent

CAMPOS = [
    ("nome", "Seu nome (ou deixe em branco): "),
    ("contexto", "Contexto — quem é você profissionalmente e o que está travado? "),
    ("objetivo_sessao", "Objetivo — o que você quer decidir/saber ao final da sessão? "),
    ("historico", "Histórico — o que você já tentou e o que funcionou/não funcionou? "),
    ("hipoteses", "Hipóteses — o que você acha que pode estar por trás do travamento? "),
    ("nao_discutir", "O que NÃO discutir na sessão (ou deixe em branco)? "),
]


def carregar_prompt() -> str:
    return (BASE / "prompts" / "preparador.md").read_text(encoding="utf-8")


def coletar_interativo() -> dict[str, str]:
    print("=" * 60)
    print("RUMEIA — Preparador Pré-Sessão (dossiê para o mentor)")
    print("=" * 60)
    print()
    print("Responda de forma curta; deixe em branco o que não souber.")
    print()
    dados: dict[str, str] = {}
    for chave, pergunta in CAMPOS:
        try:
            valor = input(pergunta).strip()
        except (EOFError, KeyboardInterrupt):
            print("\nColeta encerrada.")
            break
        if valor:
            dados[chave] = valor
    return dados


def montar_contexto(dados: dict) -> str:
    linhas = [
        "Abaixo estão as informações fornecidas pelo usuário. "
        "Use SOMENTE o que foi dito; o que não foi informado, marque como "
        "'não informado'.",
        "",
        f"Data da geração: {date.today().isoformat()}",
        "",
    ]
    rotulos = {
        "nome": "Nome",
        "contexto": "Contexto",
        "objetivo_sessao": "Objetivo da sessão",
        "historico": "Histórico relevante",
        "hipoteses": "Hipóteses do usuário",
        "nao_discutir": "O que NÃO discutir",
    }
    for chave, rotulo in rotulos.items():
        valor = dados.get(chave)
        linhas.append(f"{rotulo}: {valor if valor else 'não informado'}")
    # Campos extras do JSON (se houver) entram como estão.
    for chave, valor in dados.items():
        if chave not in rotulos:
            linhas.append(f"{chave}: {valor}")
    linhas.append("")
    linhas.append("Gere agora o dossiê pré-sessão no formato Markdown definido "
                 "no seu system prompt (máx. 1 página).")
    return "\n".join(linhas)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Gera o dossiê pré-sessão do Rumeia (IA Copiloto)."
    )
    parser.add_argument(
        "--respostas",
        type=Path,
        help="Arquivo JSON com as respostas do usuário.",
    )
    parser.add_argument(
        "--saida",
        type=Path,
        help="Arquivo onde salvar o dossiê (ex.: dossie.md). "
        "Sem ele, o dossiê é impresso no terminal.",
    )
    args = parser.parse_args(argv)

    if args.respostas:
        try:
            dados = json.loads(args.respostas.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as erro:
            print(f"Não consegui ler o arquivo de respostas: {erro}", file=sys.stderr)
            return 1
        if not isinstance(dados, dict):
            print("O arquivo de respostas deve conter um objeto JSON.", file=sys.stderr)
            return 1
    else:
        dados = coletar_interativo()

    if not dados:
        print("Nenhuma informação fornecida. Nada para preparar — até a próxima.")
        return 0

    print("Gerando o dossiê pré-sessão com o Grok... (aguarde)\n")
    try:
        resultado = chamar_grok(
            system=carregar_prompt(),
            user=montar_contexto(dados),
            temperature=0.5,
        )
    except RuntimeError as erro:
        print(f"Não foi possível gerar o dossiê:\n{erro}", file=sys.stderr)
        return 1

    if args.saida:
        args.saida.write_text(resultado + "\n", encoding="utf-8")
        print(f"Dossiê salvo em: {args.saida}")
    else:
        print(resultado)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
