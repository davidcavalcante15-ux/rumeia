"""Cliente fino do Grok (xAI) para o IA Copiloto do Rumeia.

Usa o SDK OpenAI com base_url da xAI (API compatível com OpenAI):
https://api.x.ai/v1

Configuração via ambiente (ou arquivo .env na raiz do projeto):
    XAI_API_KEY  — chave da xAI (obrigatória para chamar a API)
    GROK_MODEL   — modelo (padrão: "grok-4")

O import deste módulo NÃO exige o SDK instalado: o `import openai` é
preguiçoso, feito dentro de `chamar_grok`. Sem o SDK, só a chamada falha —
com uma mensagem clara — e o import do módulo continua funcionando.
"""

from __future__ import annotations

import os
from pathlib import Path

# Carrega o .env se existir (e se python-dotenv estiver instalado).
# Falhar silenciosamente aqui é intencional: sem .env, valem as variáveis
# de ambiente; sem python-dotenv, nada quebra.
try:
    from dotenv import load_dotenv

    load_dotenv(Path(__file__).resolve().parent / ".env")
except ImportError:  # pragma: no cover - dotenv ausente
    pass

MODELO_PADRAO = "grok-4"
BASE_URL = "https://api.x.ai/v1"

ERRO_SEM_CHAVE = (
    "Falta a chave da API do Grok.\n"
    "Defina XAI_API_KEY no .env — veja .env.example\n"
    "(obtenha a chave em https://console.x.ai e copie .env.example para .env)."
)

ERRO_SEM_SDK = (
    "O SDK OpenAI não está instalado.\n"
    "Rode: pip install -r requirements.txt\n"
    "(o cliente Grok usa o SDK OpenAI com base_url https://api.x.ai/v1)."
)


def obter_chave() -> str | None:
    """Retorna a XAI_API_KEY do ambiente, ou None se não definida."""
    chave = os.environ.get("XAI_API_KEY", "").strip()
    return chave or None


def obter_modelo() -> str:
    """Retorna o GROK_MODEL do ambiente, ou o padrão."""
    return os.environ.get("GROK_MODEL", "").strip() or MODELO_PADRAO


def chamar_grok(system: str, user: str, temperature: float = 0.7) -> str:
    """Chama o Grok e retorna o texto da resposta.

    Args:
        system: system prompt (ex.: conteúdo de prompts/mapeador.md).
        user: mensagem do usuário / contexto da conversa.
        temperature: criatividade da resposta (padrão 0.7).

    Raises:
        RuntimeError: com mensagem clara e amigável se faltar a chave
            (XAI_API_KEY) ou se o SDK OpenAI não estiver instalado.
    """
    chave = obter_chave()
    if not chave:
        raise RuntimeError(ERRO_SEM_CHAVE)

    try:
        from openai import OpenAI
    except ImportError:
        raise RuntimeError(ERRO_SEM_SDK) from None

    cliente = OpenAI(api_key=chave, base_url=BASE_URL)
    resposta = cliente.chat.completions.create(
        model=obter_modelo(),
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        temperature=temperature,
    )
    return (resposta.choices[0].message.content or "").strip()
