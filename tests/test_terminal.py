import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import call, patch

import app
import menu


class LimpezaDeTelaTest(unittest.TestCase):
    def comandos_ao_entrar_e_sair(self, plataforma, ambiente, interativo=True):
        saida = io.StringIO()
        with patch.object(menu.os, 'name', plataforma), patch.dict(menu.os.environ, ambiente, clear=True):
            with redirect_stdout(saida), patch.object(saida, 'isatty', return_value=interativo):
                with patch.object(menu.os, 'system') as executar, patch('builtins.input', return_value='4'):
                    app.main()

        self.assertIn('Finalizando o app', saida.getvalue())
        return executar.call_args_list

    def test_usa_cls_no_windows(self):
        comandos = self.comandos_ao_entrar_e_sair('nt', {})

        self.assertEqual(comandos, [call('cls'), call('cls')])

    def test_usa_clear_em_terminal_posix(self):
        comandos = self.comandos_ao_entrar_e_sair('posix', {'TERM': 'xterm'})

        self.assertEqual(comandos, [call('clear'), call('clear')])

    def test_preserva_saida_redirecionada(self):
        for plataforma in ('nt', 'posix'):
            with self.subTest(plataforma=plataforma):
                comandos = self.comandos_ao_entrar_e_sair(plataforma, {'TERM': 'xterm'}, interativo=False)

                self.assertEqual(comandos, [])

    def test_ignora_terminal_posix_sem_suporte_a_limpeza(self):
        for ambiente in ({}, {'TERM': 'dumb'}):
            with self.subTest(ambiente=ambiente):
                comandos = self.comandos_ao_entrar_e_sair('posix', ambiente)

                self.assertEqual(comandos, [])
