# FinData — Inteligência Financeira

Plataforma de inteligência econômica para coletar, organizar, transformar e visualizar indicadores macroeconômicos do Brasil a partir de fontes públicas oficiais.

> Projeto de portfólio com foco em Engenharia de Dados, Analytics e desenvolvimento de aplicações orientadas a dados.

## Objetivo

Construir um fluxo de dados reproduzível que integre séries econômicas públicas, mantenha histórico das cargas e disponibilize indicadores confiáveis para análise.

## Indicadores planejados

- Taxa Selic
- IPCA e inflação acumulada
- Taxa de câmbio (BRL)
- Indicadores de atividade econômica
- Indicadores fiscais selecionados

## Arquitetura

```text
Fontes oficiais (BCB / IBGE / Tesouro)
              |
        Ingestão Python
              |
      Bronze → Silver → Gold
              |
          PostgreSQL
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
| Automação inicial | GitHub Actions |
| Ambiente reproduzível | Docker |

## Fontes de dados

- [Banco Central — Dados Abertos](https://dadosabertos.bcb.gov.br/)
- [Banco Central — SGS](https://www3.bcb.gov.br/sgspub/)
- [IBGE — APIs](https://servicodados.ibge.gov.br/api/docs/)
- [Portal Brasileiro de Dados Abertos](https://dados.gov.br/)

Os códigos das séries, periodicidade, unidades e regras de atualização serão documentados junto de cada conjunto de dados. Indicadores só serão publicados após validação da origem e do significado estatístico.

## Estrutura do projeto

```text
findata-inteligencia-financeira/
├── app/                 # Aplicação Streamlit
├── data/                # Dados locais (não versionados)
├── database/
│   └── sql/             # DDL e consultas
├── docs/                # Arquitetura e dicionário de dados
├── pipelines/           # Fluxos de ingestão e transformação
├── src/
│   └── findata/         # Código reutilizável
├── tests/               # Testes automatizados
├── .env.example
├── .gitignore
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Qualidade e confiabilidade

- Validar esquema, tipos, datas e valores recebidos.
- Registrar data/hora da coleta e origem de cada registro.
- Evitar duplicidade com chaves naturais e cargas idempotentes.
- Tratar limites de API, erros HTTP e tentativas de reprocessamento.
- Testar transformações e regras de negócio.
- Documentar limitações e alterações metodológicas das fontes.

## Roadmap

- [x] Criar repositório e documentação inicial
- [ ] Definir catálogo de séries e metadados
- [ ] Implementar primeira ingestão do Banco Central
- [ ] Persistir dados brutos e tratados no PostgreSQL
- [ ] Criar camada analítica Gold
- [ ] Desenvolver aplicação Streamlit
- [ ] Automatizar execução e monitoramento
- [ ] Adicionar testes e documentação de deploy

## Status

**Em desenvolvimento — fase de fundação.**

---

Desenvolvido por [@saulo445](https://github.com/saulo445).
