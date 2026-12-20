import pytest

import app


@pytest.mark.parametrize("entrada", ["", " \t "], ids=["vazia", "so-espacos"])
def test_menu_aceita_nova_acao_depois_de_opcao_em_branco(monkeypatch, capsys, entrada):
    escolhas = iter([entrada, "", "2", "", "4"])
    monkeypatch.setattr("builtins.input", lambda _: next(escolhas))
    monkeypatch.setattr("menu.os.system", lambda _: 0)

    app.main()

    saida = capsys.readouterr().out
    assert saida.count("Opção inválida!") == 1
    assert saida.index("Opção inválida!") < saida.index("Listando restaurantes")
    assert saida.index("Listando restaurantes") < saida.index("Finalizando o app")
