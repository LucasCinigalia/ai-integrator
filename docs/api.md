# API e endpoints

Documentação dos endpoints REST expostos pelo API Integrator.

## Base URL

`http://localhost:8000` (desenvolvimento)

## Endpoints gerais

### Root

```http
GET /
```

Retorna informações básicas (nome, versão, status e links para docs, health, métricas e prefixo RD Conversas).

### Health check

```http
GET /health
```

Retorna o status de saúde da aplicação.

### Métricas

```http
GET /metrics
```

Retorna estatísticas de uso da aplicação (ver `app/core/metrics.py`).

## RD Station Conversas

Rotas sob o prefixo **`/v1`** (ex.: `/v1/rd-conversas/messages/history`). Detalhes e modelos no **Swagger** em `/docs` ou em `.specs/features/` conforme a feature.

## Autenticação

O cliente HTTP interno (`RDConversasClient` / configuração Tallos) usa o token configurado em `API_TOKEN` e, quando aplicável, JWT/chaves conforme documentação da API externa.

O `ExternalAPIClient` (camada genérica) usa JWT automático via `JWTManager` para requisições à `API_BASE_URL`, quando utilizado em integrações futuras.
