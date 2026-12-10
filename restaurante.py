"""Funções relacionadas ao cadastro, listagem e estado dos restaurantes.

Separado de app.py para deixar a lógica de domínio (dados e regras dos
restaurantes) independente da camada de menu/entrada do usuário, e mais
fácil de testar isoladamente (ver backlog: testes automatizados).
"""

restaurantes = [
    {'nome': 'Praça', 'categoria': 'Japonesa', 'ativo': False},
    {'nome': 'Pizza Suprema', 'categoria': 'Pizza', 'ativo': True},
    {'nome': 'Cantina', 'categoria': 'Italiano', 'ativo': False},
]


def cadastrar_novo_restaurante(nome_do_restaurante, categoria):
    ''' Cadastra um novo restaurante na lista de restaurantes

    Inputs:
    - nome_do_restaurante: str - Nome do restaurante
    - categoria: str - Categoria do restaurante

    Outputs:
    - Adiciona um novo restaurante à lista de restaurantes
    '''
    dados_do_restaurante = {'nome': nome_do_restaurante, 'categoria': categoria, 'ativo': False}
    restaurantes.append(dados_do_restaurante)


def listar_restaurantes():
    ''' Monta a listagem dos restaurantes já formatada para exibição

    Outputs:
    - Retorna uma lista de strings, uma por restaurante, já formatada
    '''
    linhas = []
    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria = restaurante['categoria']
        ativo = 'ativado' if restaurante['ativo'] else 'desativado'
        linhas.append(f'- {nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}')

    return linhas


def alternar_estado_restaurante(nome_restaurante):
    ''' Altera o estado ativo/desativado de um restaurante

    Inputs:
    - nome_restaurante: str - Nome do restaurante a ter o estado alternado

    Outputs:
    - Retorna uma tupla (encontrado, ativo):
      - encontrado: bool - se o restaurante foi encontrado na lista
      - ativo: bool - o novo estado do restaurante (irrelevante se não encontrado)
    '''
    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante['ativo'] = not restaurante['ativo']
            return True, restaurante['ativo']

    return False, False
