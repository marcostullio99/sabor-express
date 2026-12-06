import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import app


class MenuTest(unittest.TestCase):
    def rodar_menu(self, entradas):
        saida = io.StringIO()
        with patch('builtins.input', side_effect=entradas), patch.object(app.os, 'system'):
            with redirect_stdout(saida):
                app.main()
        return saida.getvalue()

    def test_fluxo_cadastra_alterna_lista_e_sai(self):
        with patch.object(app, 'restaurantes', []):
            saida = self.rodar_menu([
                '1', 'Bistrô', 'Francesa', '',
                '2', '',
                '3', 'Bistrô', '',
                '2', '',
                '4',
            ])
            self.assertEqual(app.restaurantes, [
                {'nome': 'Bistrô', 'categoria': 'Francesa', 'ativo': True},
            ])

        self.assertIn('O restaurante Bistrô foi cadastrado com sucesso!', saida)
        self.assertRegex(saida, r'(?m)^- Bistrô +\| Francesa +\| desativado$')
        self.assertRegex(saida, r'(?m)^- Bistrô +\| Francesa +\| ativado$')
        self.assertIn('Finalizando o app', saida)

    def test_fluxo_opcoes_invalidas_voltam_ao_menu(self):
        saida = self.rodar_menu(['texto', '', '99', '', '4'])

        self.assertEqual(saida.count('Opção inválida!'), 2)
        self.assertIn('Finalizando o app', saida)

    def test_menu_suporta_sessao_longa(self):
        saida = self.rodar_menu(['2', ''] * 1200 + ['4'])

        self.assertEqual(saida.count('Listando restaurantes'), 1200)
        self.assertIn('Finalizando o app', saida)

    def test_erro_na_acao_nao_vira_opcao_invalida(self):
        with patch.object(app, 'cadastrar_novo_restaurante', side_effect=ValueError('falha na ação')):
            with self.assertRaisesRegex(ValueError, 'falha na ação'):
                self.rodar_menu(['1', '', '4'])
