import pytest

import app
import restaurante


@pytest.mark.parametrize(
    "nome_invalido,categoria_invalida",
    [("", "Brasileira"), ("Bistrô de Teste", " \t ")],
    ids=["nome-vazio", "categoria-em-branco"],
)
def test_cadastro_pede_os_dados_novamente_apos_entrada_em_branco(
    monkeypatch, capsys, nome_invalido, categoria_invalida
):
    cadastrados = []
    entradas = iter(("1", nome_invalido, categoria_invalida, "  Café Central  ", "  Brasileira  ", "", "4"))
    monkeypatch.setattr(restaurante, "restaurantes", cadastrados)
    monkeypatch.setattr("builtins.input", lambda _: next(entradas))
    monkeypatch.setattr("menu.os.system", lambda _: 0)

    app.main()

    saida = capsys.readouterr().out
    assert saida.count("Tente novamente.") == 1
    assert saida.count("foi cadastrado com sucesso!") == 1
    assert saida.index("Tente novamente.") < saida.index("foi cadastrado com sucesso!")
    assert cadastrados == [{"nome": "Café Central", "categoria": "Brasileira", "ativo": False}]
