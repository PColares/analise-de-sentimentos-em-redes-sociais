# Arquitetura do Projeto

## Visão Geral

O projeto é uma aplicação web desenvolvida em Flask, organizada em módulos para separar responsabilidades de interface, autenticação, persistência e integração externa.

## Componentes

- Frontend: templates HTML renderizados pelo Flask
- Backend: views, rotas e lógica de negócio
- Persistência: SQLAlchemy com SQLite
- Integração externa: API do Twitter via Tweepy
- Análise: processamento de texto e análise de sentimento com TextBlob

## Fluxo de Execução

1. O usuário acessa a aplicação pelo navegador.
2. O sistema realiza autenticação e controla a sessão do usuário.
3. O usuário informa uma palavra-chave para análise.
4. A aplicação consulta a API do Twitter.
5. Os dados são processados e convertidos em um gráfico de análise de sentimento.
6. O resultado é exibido em uma página de dashboard.
