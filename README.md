# Análise de Sentimentos em Redes Sociais

## Visão Geral

Este projeto consiste em uma aplicação web desenvolvida em Python com Flask para realizar análise de sentimento de publicações no Twitter com base em palavras-chave informadas pelo usuário. A solução integra desenvolvimento web, mineração de dados e processamento de linguagem natural em uma interface simples e funcional.

## Objetivo

Desenvolver uma ferramenta que permita acompanhar percepções públicas sobre temas específicos em redes sociais, com foco em identificar tendências positivas, neutras e negativas a partir de comentários e postagens coletados na plataforma Twitter.

## Contexto Acadêmico

Este projeto foi desenvolvido como uma proposta de projeto integrador, reunindo conceitos de:

- programação web,
- banco de dados,
- integração com APIs,
- análise de dados,
- visualização de resultados.

## Funcionalidades

- Cadastro e autenticação de usuários
- Consulta de palavras-chave para análise
- Integração com a API do Twitter
- Processamento de textos e análise de sentimento
- Geração de gráfico para visualização dos resultados
- Interface web para navegação e apresentação dos dados

## Tecnologias Utilizadas

- Python
- Flask
- SQLAlchemy
- SQLite
- Tweepy
- Pandas
- TextBlob
- Matplotlib

## Estrutura do Projeto

A aplicação é organizada em módulos com responsabilidades bem definidas:

- `main.py`: ponto de entrada da aplicação
- `website/__init__.py`: criação da aplicação Flask e configuração do banco de dados
- `website/views.py`: rotas e lógica de navegação
- `website/auth.py`: autenticação e gerenciamento de usuários
- `website/models.py`: modelos de dados
- `website/twitterfy.py`: coleta de dados e análise de sentimento
- `website/templates/`: páginas HTML da interface

## Requisitos

- Python 3.10+
- pip
- Credenciais válidas para a API do Twitter

## Instalação

1. Clone o repositório:

```bash
git clone https://github.com/PColares/analise-de-sentimentos-em-redes-sociais.git
cd analise-de-sentimentos-em-redes-sociais
```

2. Crie e ative um ambiente virtual:

```bash
python -m venv .venv
source .venv/bin/activate
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

4. Configure as variáveis de ambiente com as credenciais do Twitter:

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

6. Acesse a aplicação em:

```text
http://127.0.0.1:5000/
```

## Documentação Adicional

- [docs/arquitetura.md](docs/arquitetura.md)
- [docs/execucao.md](docs/execucao.md)
- [docs/diagrama.md](docs/diagrama.md)

## Tratamento de Erros

A aplicação fornece mensagens de erro para cenários como:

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
