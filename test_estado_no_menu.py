import pytest

import app
import restaurante


@pytest.mark.parametrize(
    "nome_digitado,estado_inicial,estado_final,mensagem",
    [
        ("Sem cadastro", True, True, "O restaurante não foi encontrado"),
        ("Café Central", False, True, "O restaurante Café Central foi ativado com sucesso"),
        ("Café Central", True, False, "O restaurante Café Central foi desativado com sucesso"),
    ],
    ids=["inexistente", "ativar", "desativar"],
)
def test_alternar_estado_informa_resultado_e_volta_ao_menu(
    monkeypatch, capsys, nome_digitado, estado_inicial, estado_final, mensagem
):
    cadastrados = [{"nome": "Café Central", "categoria": "Brasileira", "ativo": estado_inicial}]
    entradas = iter(("3", nome_digitado, "", "2", "", "4"))
    monkeypatch.setattr(restaurante, "restaurantes", cadastrados)
    monkeypatch.setattr("builtins.input", lambda _: next(entradas))
    monkeypatch.setattr("menu.os.system", lambda _: 0)

    app.main()

    saida = capsys.readouterr().out
    assert saida.index(mensagem) < saida.index("Listando restaurantes")
    assert saida.index("Listando restaurantes") < saida.index("Finalizando o app")
    assert cadastrados == [{"nome": "Café Central", "categoria": "Brasileira", "ativo": estado_final}]
