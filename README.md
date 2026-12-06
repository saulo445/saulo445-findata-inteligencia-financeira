# FinData — Inteligência Financeira

Plataforma de inteligência econômica para coletar, organizar, transformar e visualizar indicadores macroeconômicos do Brasil a partir de fontes públicas oficiais.

> Projeto de portfólio com foco em Engenharia de Dados, Analytics e desenvolvimento de aplicações orientadas a dados.

## Objetivo

Construir um fluxo de dados reproduzível que integre séries econômicas públicas, mantenha histórico das cargas e disponibilize indicadores confiáveis para análise.

## Primeiro indicador: Meta Selic

A primeira pipeline utiliza a série SGS **432**, que representa a Meta Selic definida pelo Copom, em percentual ao ano (% a.a.). Ela não representa a taxa efetiva diária das operações compromissadas (SGS 11).

Consulte o [catálogo de dados](docs/data_catalog.md) para conceitos, unidades e regras de ingestão.

## Arquitetura

```text
Banco Central (SGS)
        |
  Ingestão Python
        |
 Validação e padronização
        |
 PostgreSQL - Bronze
        |
  SQL / Camada analítica
        |
 Aplicação Streamlit
```

## Stack

| Camada | Tecnologia |
|---|---|
| Ingestão e transformação | Python |
| Armazenamento | PostgreSQL |
| Modelagem e análise | SQL |
| Aplicação | Streamlit |
| Automação planejada | GitHub Actions |
| Ambiente reproduzível | Docker |

## Estrutura do projeto

```text
findata-inteligencia-financeira/
├── app/                         # Aplicação Streamlit
├── data/                        # Dados locais (não versionados)
├── database/sql/                # DDL e consultas SQL
├── docs/                        # Arquitetura e catálogo de dados
├── pipelines/                   # Execução dos pipelines
├── src/findata/
│   ├── sources/                 # Clientes de fontes externas
│   └── storage/                 # Persistência
├── tests/                       # Testes automatizados
├── .env.example
├── docker-compose.yml
├── pyproject.toml
└── requirements.txt
```

## Executar localmente

Pré-requisitos: Python 3.10+, Docker e Docker Compose.

1. Clone o repositório e entre na pasta.
2. Crie seu arquivo de ambiente:

   ```bash
   cp .env.example .env
   ```

   Ajuste as credenciais locais no arquivo `.env`. Nunca versione esse arquivo.

3. Suba o PostgreSQL:

   ```bash
   docker compose up -d postgres
   ```

4. Instale o projeto em modo editável:

   ```bash
   pip install -e ".[dev,dashboard]"
   ```

5. Crie a tabela Bronze:

   Linux/macOS:
   ```bash
   docker compose exec -T postgres psql -U findata -d findata < database/sql/001_create_bronze_selic.sql
   ```

   PowerShell:
   ```powershell
   Get-Content database/sql/001_create_bronze_selic.sql | docker compose exec -T postgres psql -U findata -d findata
   ```

6. Execute a ingestão (exemplo de período):

   ```bash
   python pipelines/ingest_selic.py --start 2025-01-01 --end 2025-12-31
   ```

   Sem argumentos, o pipeline consulta os últimos 365 dias.

7. Rode os testes:

   ```bash
   pytest
   ```

## Fontes de dados

- [Banco Central — SGS 432: Meta Selic](https://dadosabertos.bcb.gov.br/dataset/432-taxa-de-juros---meta-selic-definida-pelo-copom)
- [Banco Central — SGS 11: Taxa Selic efetiva](https://dadosabertos.bcb.gov.br/dataset/11-taxa-de-juros---selic)
- [IBGE — APIs](https://servicodados.ibge.gov.br/api/docs/)
- [Portal Brasileiro de Dados Abertos](https://dados.gov.br/)

## Qualidade e confiabilidade

- Validar esquema, tipos, datas e valores recebidos.
- Registrar data/hora da coleta e origem de cada registro.
- Evitar duplicidade com chave natural e cargas idempotentes.
- Tratar limites de API, erros HTTP e tentativas de reprocessamento.
- Testar transformações e regras de negócio.
- Documentar limitações e alterações metodológicas das fontes.

## Roadmap

- [x] Criar repositório e documentação inicial
- [x] Implementar cliente da API SGS para Meta Selic
- [x] Criar tabela Bronze e persistência idempotente
- [x] Adicionar testes unitários de parsing e validação
- [ ] Executar primeira carga integrada no PostgreSQL
- [ ] Definir catálogo de séries adicionais (IPCA, câmbio e atividade)
- [ ] Criar camada Silver e Gold
- [ ] Desenvolver aplicação Streamlit
- [ ] Automatizar execução e monitoramento
- [ ] Adicionar testes de integração e documentação de deploy

## Status

**Em desenvolvimento — primeira pipeline implementada; execução integrada pendente.**

---

Desenvolvido por [@saulo445](https://github.com/saulo445).
