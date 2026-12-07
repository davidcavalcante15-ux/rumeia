"""Pós-Sessão — CLI do IA Copiloto do Rumeia.

Recebe o resumo/notas da sessão com o mentor (via arquivo de texto ou JSON,
ou modo interativo simples) e gera o plano de ação em Markdown usando
prompts/pos_sessao.md.

Regras que o prompt impõe (e que este CLI respeita na montagem do contexto):
- só entra no plano o que apareceu na sessão — nada inventado;
- no máximo 5 compromissos, cada um com dono, prazo e critério de feito;
- sugestões do mentor não confirmadas vão para "a confirmar", nunca como
  compromisso; datas não combinadas viram "prazo a definir com o mentor".

Uso:
    # Com arquivo de texto (resumo livre da sessão):
    python3 pos_sessao.py --resumo resumo.txt
    python3 pos_sessao.py --resumo resumo.txt --saida plano.md

    # Com arquivo JSON:
    python3 pos_sessao.py --resumo sessao.json --saida plano.md

    # Modo interativo (o script pergunta um campo por vez):
    python3 pos_sessao.py

O arquivo JSON deve ser um objeto com as chaves que você tiver, por exemplo:
    {
      "data_sessao": "2026-12-07",
      "objetivo_sessao": "Decidir se migro para dados ou fico e mudo por dentro",
      "resumo": "O mentor disse que...",
      "notas": "Anotações livres da sessão...",
      "proxima_sessao": "2026-12-14"
    }
Chaves ausentes viram "não informado" — o plano nunca inventa informação.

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
    ("data_sessao", "Data da sessão (AAAA-MM-DD; vazio = hoje): "),
    ("objetivo_sessao", "Objetivo — o que a sessão deveria decidir/resolver? "),
    ("resumo", "Resumo — o que o mentor disse e o que foi combinado? "),
    ("notas", "Notas — anotações livres da sessão (ou deixe em branco)? "),
    ("proxima_sessao", "Próxima sessão — data combinada (ou deixe em branco)? "),
]


def carregar_prompt() -> str:
    return (BASE / "prompts" / "pos_sessao.md").read_text(encoding="utf-8")


def coletar_interativo() -> dict[str, str]:
    print("=" * 60)
    print("RUMEIA — Pós-Sessão (plano de ação)")
    print("=" * 60)
    print()
    print("Cole aqui o que aconteceu na sessão. Só entra no plano o que")
    print("você informar — nada é inventado.")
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


def ler_resumo(caminho: Path) -> dict:
    """Lê o resumo da sessão: JSON vira dict; texto vira {"resumo": ...}."""
    texto = caminho.read_text(encoding="utf-8")
    if caminho.suffix.lower() == ".json":
        dados = json.loads(texto)
        if not isinstance(dados, dict):
            raise ValueError("O arquivo JSON deve conter um objeto.")
        return dados
    return {"resumo": texto.strip()}


def montar_contexto(dados: dict) -> str:
    linhas = [
        "Abaixo estão as informações da sessão com o mentor. "
        "Use SOMENTE o que foi dito; o que não foi informado, marque como "
        "'não informado' ou 'prazo a definir com o mentor'. "
        "Nunca invente compromissos, datas ou critérios.",
        "",
        f"Data da geração: {date.today().isoformat()}",
        "",
    ]
    rotulos = {
        "data_sessao": "Data da sessão",
        "objetivo_sessao": "Objetivo da sessão",
        "resumo": "Resumo da sessão",
        "notas": "Notas da sessão",
        "proxima_sessao": "Próxima sessão combinada",
    }
    for chave, rotulo in rotulos.items():
        valor = dados.get(chave)
        linhas.append(f"{rotulo}: {valor if valor else 'não informado'}")
    # Campos extras do JSON (se houver) entram como estão.
    for chave, valor in dados.items():
        if chave not in rotulos:
            linhas.append(f"{chave}: {valor}")
    linhas.append("")
    linhas.append("Gere agora o plano de ação no formato Markdown definido "
                 "no seu system prompt (máx. 5 compromissos).")
    return "\n".join(linhas)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Gera o plano de ação pós-sessão do Rumeia (IA Copiloto)."
    )
    parser.add_argument(
        "--resumo",
        type=Path,
        help="Arquivo com o resumo da sessão (.txt ou .json).",
    )
    parser.add_argument(
        "--saida",
        type=Path,
        help="Arquivo onde salvar o plano (ex.: plano.md). "
        "Sem ele, o plano é impresso no terminal.",
    )
    args = parser.parse_args(argv)

    if args.resumo:
        try:
            dados = ler_resumo(args.resumo)
        except (OSError, json.JSONDecodeError, ValueError) as erro:
            print(f"Não consegui ler o resumo da sessão: {erro}", file=sys.stderr)
            return 1
    else:
        dados = coletar_interativo()

    if not dados or not any(str(v).strip() for v in dados.values()):
        print("Nenhuma informação fornecida. Nada para planejar — até a próxima.")
        return 0

    print("Gerando o plano de ação com o Grok... (aguarde)\n")
    try:
        resultado = chamar_grok(
            system=carregar_prompt(),
            user=montar_contexto(dados),
            temperature=0.5,
        )
    except RuntimeError as erro:
        print(f"Não foi possível gerar o plano:\n{erro}", file=sys.stderr)
        return 1

    if args.saida:
        args.saida.write_text(resultado + "\n", encoding="utf-8")
        print(f"Plano de ação salvo em: {args.saida}")
    else:
        print(resultado)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
