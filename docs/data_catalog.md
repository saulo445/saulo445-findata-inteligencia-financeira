# Catálogo de dados — primeira fonte

## Meta Selic diária

| Atributo | Definição |
|---|---|
| Fonte | Banco Central do Brasil — SGS |
| Código SGS | 432 |
| Conceito | Meta para a taxa Selic definida pelo Copom |
| Unidade | Percentual ao ano (% a.a.) |
| Periodicidade | Diária |
| Destino Bronze | `bronze.bcb_meta_selic_daily` |
| Chave natural | `observation_date + series_code` |

**Atenção:** esta série representa a meta definida pelo Copom. Ela não deve ser confundida com a taxa média diária das operações compromissadas, disponível na série SGS 11 (% ao dia).

### Documentação oficial

- [Conjunto de dados SGS 432 — Meta Selic](https://dadosabertos.bcb.gov.br/dataset/432-taxa-de-juros---meta-selic-definida-pelo-copom)
- [Conjunto de dados SGS 11 — Taxa Selic efetiva (% ao dia)](https://dadosabertos.bcb.gov.br/dataset/11-taxa-de-juros---selic)
- [API de dados do Banco Central](https://dadosabertos.bcb.gov.br/)

### Regras de ingestão

- Consultar sempre com intervalo explícito de datas.
- Interpretar datas no formato `dd/mm/aaaa`.
- Armazenar valores como decimal, sem conversão para ponto flutuante.
- Ordenar por data e rejeitar duplicidades na resposta.
- Fazer upsert pela chave natural, permitindo reprocessamento idempotente.
- Registrar fonte e timestamp da coleta.

A API SGS passou a limitar consultas diárias a intervalos de até 10 anos; o pipeline usa por padrão os últimos 365 dias e permite informar datas manualmente.
