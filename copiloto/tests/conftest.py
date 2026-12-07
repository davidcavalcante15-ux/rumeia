"""Configuração dos testes do IA Copiloto do Rumeia.

Coloca o diretório copiloto/ no sys.path para que os módulos
(cliente_grok, mapeador, preparador, pos_sessao, simulador, demo)
possam ser importados diretamente pelos testes.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
