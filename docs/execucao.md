# Guia de Execução Local

## Pré-requisitos

- Python 3.10+
- pip
- Conta de desenvolvedor no Twitter para obter as credenciais da API

## Passo a passo

1. Crie um ambiente virtual:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Instale as dependências:

```bash
pip install -r requirements.txt
```

3. Copie o arquivo de exemplo de ambiente:

```bash
cp .env.example .env
```

4. Preencha as variáveis no arquivo `.env` com as credenciais do Twitter.

5. Inicie a aplicação:

```bash
python main.py
```

6. Acesse a interface em `http://127.0.0.1:5000/`.

## Resolução de Problemas

- Se a aplicação informar que as credenciais não foram configuradas, verifique o arquivo `.env`.
- Se a busca não retornar resultados, confirme se a palavra-chave está correta e se a API do Twitter está operacional.
- Se o projeto não iniciar, verifique se todas as dependências foram instaladas corretamente.
