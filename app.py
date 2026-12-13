from menu import (
    exibir_nome_do_programa,
    exibir_opcoes,
    exibir_subtitulo,
    limpar_tela,
    voltar_ao_menu_principal,
    opcao_invalida,
    finalizar_app,
)
from restaurante import (
    cadastrar_novo_restaurante,
    listar_restaurantes,
    alternar_estado_restaurante,
    dados_do_restaurante_sao_validos,
    TAMANHO_MAXIMO_NOME,
)


def cadastrar_restaurante_interativo():
    ''' Pede os dados de um novo restaurante ao usuário e o cadastra

    Pede os dados novamente enquanto nome ou categoria estiverem vazios ou
    ultrapassarem o tamanho máximo permitido, em vez de cadastrar um
    restaurante com dado inválido.

    Outputs:
    - Adiciona um novo restaurante à lista de restaurantes
    - Volta ao menu principal
    '''
    exibir_subtitulo('Cadastro de novos restaurantes')

    nome_do_restaurante = input('Digite o nome do restaurante que deseja cadastrar: ')
    categoria = input(f'Digite o nome da categoria do restaurante {nome_do_restaurante}: ')

    while not dados_do_restaurante_sao_validos(nome_do_restaurante, categoria):
        print(f'\nNome e categoria não podem ser vazios e devem ter no máximo {TAMANHO_MAXIMO_NOME} caracteres. Tente novamente.\n')
        nome_do_restaurante = input('Digite o nome do restaurante que deseja cadastrar: ')
        categoria = input(f'Digite o nome da categoria do restaurante {nome_do_restaurante}: ')

    cadastrar_novo_restaurante(nome_do_restaurante, categoria)
    print(f'O restaurante {nome_do_restaurante} foi cadastrado com sucesso!')

    voltar_ao_menu_principal()


def listar_restaurantes_interativo():
    ''' Exibe a lista de restaurantes na tela

    Outputs:
    - Exibe a lista de restaurantes na tela
    - Volta ao menu principal
    '''
    exibir_subtitulo('Listando restaurantes')

    print(f"{'Nome do restaurante'.ljust(22)} | {'Categoria'.ljust(20)} | Status")
    for linha in listar_restaurantes():
        print(linha)

    voltar_ao_menu_principal()


def alternar_estado_restaurante_interativo():
    ''' Pede o nome de um restaurante e alterna seu estado ativo/desativado

    Outputs:
    - Exibe mensagem indicando o sucesso ou falha da operação
    - Volta ao menu principal
    '''
    exibir_subtitulo('Alternando estado do restaurante')
    nome_restaurante = input('Digite o nome do restaurante que deseja alternar o estado: ')

    encontrado, ativo = alternar_estado_restaurante(nome_restaurante)

    if encontrado:
        mensagem = (f'O restaurante {nome_restaurante} foi ativado com sucesso'
                    if ativo
                    else f'O restaurante {nome_restaurante} foi desativado com sucesso')
        print(mensagem)
    else:
        print('O restaurante não foi encontrado')

    voltar_ao_menu_principal()


def escolher_opcao():
    ''' Solicita e executa a opção escolhida pelo usuário

    Outputs:
    - Executa a opção escolhida pelo usuário
    - Retorna True quando o usuário escolhe sair do programa, para o laço
    principal em main() saber quando parar
    '''
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))

        if opcao_escolhida == 1:
            cadastrar_restaurante_interativo()
        elif opcao_escolhida == 2:
            listar_restaurantes_interativo()
        elif opcao_escolhida == 3:
            alternar_estado_restaurante_interativo()
        elif opcao_escolhida == 4:
            finalizar_app()
            return True
        else:
            opcao_invalida()
    except ValueError:
        opcao_invalida()

    return False


def main():
    ''' Função principal que inicia o programa

    Antes rodava via recursão (cada opção do menu chamava main() de novo ao
    final, o que no pior caso de uso prolongado poderia esbarrar no limite
    de recursão do Python); agora usa um laço while, que sai quando
    escolher_opcao() sinaliza que o usuário escolheu a opção "Sair".
    '''
    sair = False
    while not sair:
        limpar_tela()
        exibir_nome_do_programa()
        exibir_opcoes()
        sair = escolher_opcao()


if __name__ == '__main__':
    main()
