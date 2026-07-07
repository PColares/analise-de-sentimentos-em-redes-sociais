# Projeto Integrador 2021

## Visão Geral

Este projeto consiste em uma aplicação web desenvolvida em Python com Flask para realizar análise de sentimento de publicações no Twitter com base em palavras-chave informadas pelo usuário. A aplicação permite autenticação de usuários, consulta em tempo real e visualização dos resultados por meio de gráficos.

## Objetivo

Desenvolver uma solução web que auxilie na análise de sentimentos em postagens públicas, integrando conceitos de desenvolvimento web, tratamento de dados e mineração de redes sociais.

## Funcionalidades

- Cadastro e login de usuários
- Consulta de palavras-chave
- Integração com a API do Twitter
- Análise de sentimento
- Geração de gráfico para visualização dos resultados

## Arquitetura

A aplicação é estruturada em módulos principais:

- `main.py`: ponto de entrada da aplicação
- `website/__init__.py`: criação da aplicação Flask e configuração do banco de dados
- `website/views.py`: rotas e lógica de navegação
- `website/auth.py`: autenticação e gerenciamento de usuários
- `website/models.py`: modelos de dados do SQLAlchemy
- `website/twitterfy.py`: integração com o Twitter e análise de sentimento
- `website/templates/`: páginas HTML renderizadas pela aplicação

## Requisitos

- Python 3.10+
- pip

## Instalação

1. Clone o repositório
2. Crie um ambiente virtual
3. Instale as dependências:

```bash
pip install -r requirements.txt
```

4. Defina as variáveis de ambiente para as credenciais do Twitter:

```bash
export TWITTER_API_KEY="sua-chave"
export TWITTER_API_SECRET="seu-segredo"
export TWITTER_ACCESS_TOKEN="seu-token"
export TWITTER_ACCESS_TOKEN_SECRET="seu-token-secreto"
```

5. Execute a aplicação:

```bash
python main.py
```

## Documentação de Execução

A aplicação pode ser iniciada localmente com:

```bash
python main.py
```

Acesse a aplicação em `http://127.0.0.1:5000/`.

## Tratamento de Erros

A aplicação exibe mensagens de erro amigáveis para casos como:
- credenciais ausentes,
- falha na comunicação com a API do Twitter,
- palavra-chave vazia,
- problemas de autenticação.

## Testes

Os testes básicos podem ser executados com:

```bash
pytest -q
```

## Licença

Este projeto é de uso acadêmico e pode ser adaptado conforme necessidade.
