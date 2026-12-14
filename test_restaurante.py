"""Testes para as funções de domínio extraídas para restaurante.py."""

import pytest

import restaurante


@pytest.fixture(autouse=True)
def restaurantes_de_teste(monkeypatch):
    """Isola cada teste com sua própria lista de restaurantes, para não
    depender dos dados de exemplo nem deixar um teste sujar o próximo."""
    lista = [
        {"nome": "Praça", "categoria": "Japonesa", "ativo": False},
        {"nome": "Pizza Suprema", "categoria": "Pizza", "ativo": True},
    ]
    monkeypatch.setattr(restaurante, "restaurantes", lista)
    return lista


def test_dados_validos_aceita_nome_e_categoria_normais():
    assert restaurante.dados_do_restaurante_sao_validos("Sushi House", "Japonesa") is True


def test_dados_validos_ignora_espacos_nas_pontas():
    assert restaurante.dados_do_restaurante_sao_validos("  Sushi House  ", "  Japonesa  ") is True


@pytest.mark.parametrize(
    "nome,categoria",
    [
        ("", "Japonesa"),
        ("   ", "Japonesa"),
        ("Sushi House", ""),
        ("Sushi House", "   "),
    ],
)
def test_dados_invalidos_quando_nome_ou_categoria_vazios(nome, categoria):
    assert restaurante.dados_do_restaurante_sao_validos(nome, categoria) is False


def test_dados_invalidos_quando_nome_excede_tamanho_maximo():
    nome_longo = "a" * (restaurante.TAMANHO_MAXIMO_NOME + 1)
    assert restaurante.dados_do_restaurante_sao_validos(nome_longo, "Japonesa") is False


def test_dados_invalidos_quando_categoria_excede_tamanho_maximo():
    categoria_longa = "a" * (restaurante.TAMANHO_MAXIMO_CATEGORIA + 1)
    assert restaurante.dados_do_restaurante_sao_validos("Sushi House", categoria_longa) is False


def test_cadastrar_novo_restaurante_adiciona_na_lista_com_dados_sem_espacos(restaurantes_de_teste):
    quantidade_antes = len(restaurantes_de_teste)

    restaurante.cadastrar_novo_restaurante("  Burger King  ", "  Fast Food  ")

    assert len(restaurantes_de_teste) == quantidade_antes + 1
    assert restaurantes_de_teste[-1] == {"nome": "Burger King", "categoria": "Fast Food", "ativo": False}


def test_listar_restaurantes_formata_uma_linha_por_restaurante(restaurantes_de_teste):
    linhas = restaurante.listar_restaurantes()

    assert len(linhas) == len(restaurantes_de_teste)
    assert "Praça" in linhas[0] and "desativado" in linhas[0]
    assert "Pizza Suprema" in linhas[1] and "ativado" in linhas[1]


def test_alternar_estado_restaurante_inverte_o_estado_atual(restaurantes_de_teste):
    encontrado, ativo = restaurante.alternar_estado_restaurante("Praça")

    assert encontrado is True
    assert ativo is True
    assert restaurantes_de_teste[0]["ativo"] is True


def test_alternar_estado_restaurante_nao_encontrado_retorna_false():
    encontrado, ativo = restaurante.alternar_estado_restaurante("Restaurante Inexistente")

    assert encontrado is False
    assert ativo is False
