"""Funções de exibição e navegação do menu principal do app.

Separado de app.py: concentra as funções de interface com o usuário
(prints, mensagens e pausas), deixando a lógica de domínio dos
restaurantes isolada em restaurante.py.
"""

import os
import sys


def limpar_tela():
    ''' Limpa a tela quando a saída é um terminal compatível '''
    if not sys.stdout.isatty():
        return

    if os.name == 'nt':
        os.system('cls')
    elif os.environ.get('TERM', '') not in ('', 'dumb'):
        os.system('clear')


def exibir_nome_do_programa():
    ''' Exibe o nome estilizado do programa na tela '''
    print("""
░██████╗░█████╗░██████╗░░█████╗░██████╗░ ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗ ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝ █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗ ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║ ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝ ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░
""")


def exibir_opcoes():
    ''' Exibe as opções disponíveis no menu principal '''
    print('1. Cadastrar restaurante')
    print('2. Listar restaurantes')
    print('3. Alternar estado do restaurante')
    print('4. Sair\n')


def exibir_subtitulo(texto):
    ''' Exibe um subtítulo estilizado na tela

    Inputs:
    - texto: str - O texto do subtítulo
    '''
    limpar_tela()
    linha = '*' * len(texto)
    print(linha)
    print(texto)
    print(linha)
    print()


def voltar_ao_menu_principal():
    ''' Solicita uma tecla para o usuário confirmar e voltar ao menu principal

    O retorno ao menu em si é feito pelo laço while de main(); esta função
    só pausa a execução até o usuário apertar uma tecla.
    '''
    input('\nDigite uma tecla para voltar ao menu principal ')


def opcao_invalida():
    ''' Exibe mensagem de opção inválida e retorna ao menu principal

    Outputs:
    - Retorna ao menu principal
    '''
    print('Opção inválida!\n')
    voltar_ao_menu_principal()


def finalizar_app():
    ''' Exibe mensagem de finalização do aplicativo '''
    exibir_subtitulo('Finalizando o app')
