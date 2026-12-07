"""Testes do IA Copiloto do Rumeia.

Nenhum teste chama a API real do Grok: `chamar_grok` é sempre substituída
por uma função falsa (mock) nos módulos que a usam. Os testes de
`cliente_grok` cobrem apenas as regras locais (leitura de chave/modelo e o
erro amigável sem chave) — nunca fazem chamada de rede.
"""

from __future__ import annotations

import json

import pytest

import cliente_grok
import demo
import mapeador
import pos_sessao
import preparador
import simulador


# ---------------------------------------------------------------------------
# cliente_grok
# ---------------------------------------------------------------------------
def test_obter_chave_none_sem_env(monkeypatch):
    monkeypatch.delenv("XAI_API_KEY", raising=False)
    assert cliente_grok.obter_chave() is None


def test_obter_chave_remove_espacos(monkeypatch):
    monkeypatch.setenv("XAI_API_KEY", "  chave-falsa  ")
    assert cliente_grok.obter_chave() == "chave-falsa"


def test_obter_modelo_padrao(monkeypatch):
    monkeypatch.delenv("GROK_MODEL", raising=False)
    assert cliente_grok.obter_modelo() == "grok-4"


def test_obter_modelo_do_env(monkeypatch):
    monkeypatch.setenv("GROK_MODEL", "grok-4-fast")
    assert cliente_grok.obter_modelo() == "grok-4-fast"


def test_chamar_grok_sem_chave_falha_com_mensagem_clara(monkeypatch):
    monkeypatch.delenv("XAI_API_KEY", raising=False)
    with pytest.raises(RuntimeError) as excinfo:
        cliente_grok.chamar_grok(system="s", user="u")
    assert "XAI_API_KEY" in str(excinfo.value)
    assert "console.x.ai" in str(excinfo.value)


# ---------------------------------------------------------------------------
# mapeador
# ---------------------------------------------------------------------------
def test_montar_contexto_mapeador_usa_somente_a_entrevista():
    conversa = [
        {"pergunta": "O que está travado?", "resposta": "Estou estagnado há 2 anos."}
    ]
    contexto = mapeador.montar_contexto(conversa)
    assert "O que está travado?" in contexto
    assert "Estou estagnado há 2 anos." in contexto
    assert "Use SOMENTE o que ele disse" in contexto


# ---------------------------------------------------------------------------
# preparador
# ---------------------------------------------------------------------------
def test_montar_contexto_preparador_marca_ausente_como_nao_informado():
    contexto = preparador.montar_contexto({"nome": "Ana"})
    assert "Nome: Ana" in contexto
    assert "não informado" in contexto


def test_preparador_main_json_e_saida(tmp_path, monkeypatch):
    respostas = tmp_path / "respostas.json"
    respostas.write_text(
        json.dumps({"nome": "Ana", "contexto": "Analista estagnada."}),
        encoding="utf-8",
    )
    saida = tmp_path / "dossie.md"
    monkeypatch.setattr(
        preparador, "chamar_grok", lambda **kw: "# Dossiê (falso)"
    )
    codigo = preparador.main(["--respostas", str(respostas), "--saida", str(saida)])
    assert codigo == 0
    assert saida.read_text(encoding="utf-8").strip() == "# Dossiê (falso)"


def test_preparador_main_json_invalido_retorna_1(tmp_path):
    arquivo = tmp_path / "quebrado.json"
    arquivo.write_text("{ não é json", encoding="utf-8")
    assert preparador.main(["--respostas", str(arquivo)]) == 1


# ---------------------------------------------------------------------------
# pos_sessao
# ---------------------------------------------------------------------------
def test_ler_resumo_txt_vira_dict(tmp_path):
    arquivo = tmp_path / "resumo.txt"
    arquivo.write_text("O mentor combinou 3 ações.", encoding="utf-8")
    dados = pos_sessao.ler_resumo(arquivo)
    assert dados == {"resumo": "O mentor combinou 3 ações."}


def test_ler_resumo_json_invalido_levanta_erro(tmp_path):
    arquivo = tmp_path / "sessao.json"
    arquivo.write_text('["não", "é", "objeto"]', encoding="utf-8")
    with pytest.raises(ValueError):
        pos_sessao.ler_resumo(arquivo)


def test_montar_contexto_pos_sessao_nao_inventa_datas():
    contexto = pos_sessao.montar_contexto(
        {"resumo": "O mentor sugeriu procurar vagas."}
    )
    assert "O mentor sugeriu procurar vagas." in contexto
    assert "prazo a definir com o mentor" in contexto


def test_pos_sessao_main_txt_e_saida(tmp_path, monkeypatch):
    resumo = tmp_path / "resumo.txt"
    resumo.write_text("Combinamos retomar o curso de Python.", encoding="utf-8")
    saida = tmp_path / "plano.md"
    monkeypatch.setattr(
        pos_sessao, "chamar_grok", lambda **kw: "# Plano (falso)"
    )
    codigo = pos_sessao.main(["--resumo", str(resumo), "--saida", str(saida)])
    assert codigo == 0
    assert saida.read_text(encoding="utf-8").strip() == "# Plano (falso)"


def test_pos_sessao_main_sem_dados_retorna_0(tmp_path):
    resumo = tmp_path / "vazio.txt"
    resumo.write_text("   \n", encoding="utf-8")
    assert pos_sessao.main(["--resumo", str(resumo)]) == 0


# ---------------------------------------------------------------------------
# simulador
# ---------------------------------------------------------------------------
SETUP_EXEMPLO = {
    "cenario": "Negociação salarial",
    "outro_lado": "Gestor",
    "objetivo": "Pedir um projeto novo.",
    "dificuldade": 2,
    "contexto": "Gestor novo há 2 anos.",
}


def test_montar_setup_texto_traz_todos_os_campos():
    texto = simulador.montar_setup_texto(SETUP_EXEMPLO)
    assert "Negociação salarial" in texto
    assert "Gestor" in texto
    assert "Pedir um projeto novo." in texto
    assert "2" in texto


def test_formatar_historico_uma_fala_por_linha():
    historico = [
        {"rotulo": "Gestor", "texto": "Por que agora?"},
        {"rotulo": "Você", "texto": "Porque estou pronto."},
    ]
    texto = simulador.formatar_historico(historico)
    assert texto == "Gestor: Por que agora?\nVocê: Porque estou pronto."


def test_montar_contexto_turno_traz_setup_e_transcricao():
    historico = [{"rotulo": "Gestor", "texto": "Por que agora?"}]
    contexto = simulador.montar_contexto_turno(SETUP_EXEMPLO, historico)
    assert "Negociação salarial" in contexto
    assert "Gestor: Por que agora?" in contexto
    assert "UMA fala apenas" in contexto


def test_proxima_fala_usa_o_mock(monkeypatch):
    monkeypatch.setattr(
        simulador, "chamar_grok", lambda **kw: "Fala do gestor (falsa)"
    )
    assert (
        simulador.proxima_fala(SETUP_EXEMPLO, [])
        == "Fala do gestor (falsa)"
    )


def test_gerar_feedback_usa_o_mock_e_o_marcador(monkeypatch):
    capturado: dict = {}

    def falso(**kw):
        capturado.update(kw)
        return "## Feedback (falso)"

    monkeypatch.setattr(simulador, "chamar_grok", falso)
    historico = [{"rotulo": "Você", "texto": "Quero crescer aqui."}]
    resultado = simulador.gerar_feedback(SETUP_EXEMPLO, historico)
    assert resultado == "## Feedback (falso)"
    assert simulador.MARCADOR_FEEDBACK in capturado["user"]
    assert "Quero crescer aqui." in capturado["user"]


# ---------------------------------------------------------------------------
# demo (as 4 etapas, com Grok mockado)
# ---------------------------------------------------------------------------
def test_demo_main_com_mock_roda_as_4_etapas(monkeypatch, capsys):
    monkeypatch.setattr(demo, "chamar_grok", lambda **kw: "saída (falsa)")
    monkeypatch.setattr(
        simulador, "chamar_grok", lambda **kw: "fala (falsa)"
    )
    assert demo.main() == 0
    saida = capsys.readouterr().out
    assert "Etapa 1" in saida
    assert "Etapa 2" in saida
    assert "Etapa 3" in saida
    assert "Etapa 4" in saida
    assert "Demonstração concluída" in saida


def test_demo_main_sem_chave_retorna_1(monkeypatch):
    monkeypatch.delenv("XAI_API_KEY", raising=False)
    assert demo.main() == 1
