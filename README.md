# Sabor Express 🍽️

Aplicação de terminal em Python para gerenciar restaurantes, desenvolvida durante o curso
**"Python: crie a sua primeira aplicação"** da [Alura](https://www.alura.com.br).

## Funcionalidades

- Cadastrar restaurante (nome e categoria)
- Listar restaurantes com categoria e status
- Ativar / desativar um restaurante
- Sair do programa

## Como executar

Pré-requisito: Python 3 instalado.

```bash
git clone https://github.com/marcostullio99/sabor-express.git
cd sabor-express
python app.py
```

## Conceitos praticados

- Funções e docstrings
- Listas e dicionários
- Estruturas condicionais (`if/elif/else`) e de repetição (`for`)
- Tratamento de exceções com `try/except`
- f-strings e formatação de texto (`ljust`)
- Módulo `os`
- Organização do código em módulos (`app.py`, `menu.py`, `restaurante.py`)

## Próximas melhorias

- [ ] Limpar a tela também no Linux/Mac (hoje usa só `cls`, do Windows)
- [ ] Salvar os restaurantes em banco de dados SQLite
- [ ] Adicionar testes automatizados cobrindo as funções já extraídas para restaurante.py
