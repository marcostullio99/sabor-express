import sys
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

import app
import menu


@pytest.mark.parametrize("entrada", ["texto", "99"])
def test_opcao_invalida_volta_ao_menu(monkeypatch, entrada):
    avisar = Mock()
    monkeypatch.setattr("builtins.input", lambda _: entrada)
    monkeypatch.setattr(app, "opcao_invalida", avisar)

    assert app.escolher_opcao() is False
    avisar.assert_called_once_with()


def test_erro_na_acao_nao_vira_opcao_invalida(monkeypatch):
    avisar = Mock()
    cadastrar = Mock(side_effect=ValueError("falha na ação"))
    monkeypatch.setattr("builtins.input", lambda _: "1")
    monkeypatch.setattr(app, "opcao_invalida", avisar)
    monkeypatch.setattr(app, "cadastrar_restaurante_interativo", cadastrar)

    with pytest.raises(ValueError, match="falha na ação"):
        app.escolher_opcao()

    avisar.assert_not_called()


@pytest.mark.parametrize(
    "plataforma,interativo,term,esperado",
    [
        ("nt", True, None, ["cls"]),
        ("posix", True, "xterm", ["clear"]),
        ("nt", False, None, []),
        ("posix", False, "xterm", []),
        ("posix", True, None, []),
        ("posix", True, "dumb", []),
    ],
)
def test_limpeza_respeita_o_terminal(monkeypatch, plataforma, interativo, term, esperado):
    comandos = []
    ambiente = {} if term is None else {"TERM": term}
    sistema = SimpleNamespace(name=plataforma, system=comandos.append, environ=ambiente)
    monkeypatch.setattr(menu, "os", sistema)
    monkeypatch.setattr(sys.stdout, "isatty", lambda: interativo)

    menu.limpar_tela()

    assert comandos == esperado
