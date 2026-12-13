"""Funções relacionadas ao cadastro, listagem e estado dos restaurantes.

Separado de app.py para deixar a lógica de domínio (dados e regras dos
restaurantes) independente da camada de menu/entrada do usuário, e mais
fácil de testar isoladamente (ver backlog: testes automatizados).
"""

TAMANHO_MAXIMO_NOME = 40
TAMANHO_MAXIMO_CATEGORIA = 40

restaurantes = [
    {'nome': 'Praça', 'categoria': 'Japonesa', 'ativo': False},
    {'nome': 'Pizza Suprema', 'categoria': 'Pizza', 'ativo': True},
    {'nome': 'Cantina', 'categoria': 'Italiano', 'ativo': False},
]


def dados_do_restaurante_sao_validos(nome_do_restaurante, categoria):
    ''' Confere se nome e categoria sao validos para cadastro

    Inputs:
    - nome_do_restaurante: str - Nome do restaurante
    - categoria: str - Categoria do restaurante

    Outputs:
    - Retorna True se nome e categoria, sem espacos nas pontas, nao forem
    vazios e nao ultrapassarem o tamanho maximo permitido
    (TAMANHO_MAXIMO_NOME / TAMANHO_MAXIMO_CATEGORIA); False caso contrario
    '''
    nome = nome_do_restaurante.strip()
    categoria_limpa = categoria.strip()

    if not nome or not categoria_limpa:
        return False
    if len(nome) > TAMANHO_MAXIMO_NOME or len(categoria_limpa) > TAMANHO_MAXIMO_CATEGORIA:
        return False

    return True


def cadastrar_novo_restaurante(nome_do_restaurante, categoria):
    ''' Cadastra um novo restaurante na lista de restaurantes

    Inputs:
    - nome_do_restaurante: str - Nome do restaurante
    - categoria: str - Categoria do restaurante

    Outputs:
    - Adiciona um novo restaurante à lista de restaurantes
    '''
    dados_do_restaurante = {
        'nome': nome_do_restaurante.strip(),
        'categoria': categoria.strip(),
        'ativo': False,
    }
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
