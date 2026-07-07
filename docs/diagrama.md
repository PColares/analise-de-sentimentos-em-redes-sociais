# Diagrama de Fluxo

```mermaid
flowchart TD
    A[Usuário acessa a aplicação] --> B[Autenticação]
    B --> C[Informação da palavra-chave]
    C --> D[Consulta na API do Twitter]
    D --> E[Processamento e análise de sentimento]
    E --> F[Gerar gráfico]
    F --> G[Exibir dashboard]
```
