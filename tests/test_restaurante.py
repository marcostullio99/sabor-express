import unittest
from unittest.mock import patch

import restaurante


class RestauranteTest(unittest.TestCase):
    def setUp(self):
        dados = patch.object(restaurante, 'restaurantes', [])
        self.restaurantes = dados.start()
        self.addCleanup(dados.stop)

    def test_cadastro_inicia_com_restaurante_desativado(self):
        restaurante.cadastrar_novo_restaurante('Bistrô', 'Francesa')

        self.assertEqual(self.restaurantes, [
            {'nome': 'Bistrô', 'categoria': 'Francesa', 'ativo': False},
        ])

    def test_listagem_exibe_status_e_respeita_ordem_de_cadastro(self):
        self.restaurantes.extend([
            {'nome': 'Bistrô', 'categoria': 'Francesa', 'ativo': False},
            {'nome': 'Cantina', 'categoria': 'Italiana', 'ativo': True},
        ])

        linhas = restaurante.listar_restaurantes()

        self.assertEqual(len(linhas), 2)
        self.assertRegex(linhas[0], r'^- Bistrô +\| Francesa +\| desativado$')
        self.assertRegex(linhas[1], r'^- Cantina +\| Italiana +\| ativado$')

    def test_listagem_vazia_retorna_lista_sem_linhas(self):
        self.assertEqual(restaurante.listar_restaurantes(), [])

    def test_alternancia_persiste_o_novo_status_em_ambos_os_sentidos(self):
        bistro = {'nome': 'Bistrô', 'categoria': 'Francesa', 'ativo': False}
        self.restaurantes.append(bistro)

        self.assertEqual(restaurante.alternar_estado_restaurante('Bistrô'), (True, True))
        self.assertTrue(bistro['ativo'])

        self.assertEqual(restaurante.alternar_estado_restaurante('Bistrô'), (True, False))
        self.assertFalse(bistro['ativo'])

    def test_alternancia_de_nome_desconhecido_preserva_dados(self):
        bistro = {'nome': 'Bistrô', 'categoria': 'Francesa', 'ativo': True}
        self.restaurantes.append(bistro.copy())

        resultado = restaurante.alternar_estado_restaurante('Nome inexistente')

        self.assertEqual(resultado, (False, False))
        self.assertEqual(self.restaurantes, [bistro])
