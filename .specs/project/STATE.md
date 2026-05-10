# Estado do Projeto - API Integrator

Este documento mantém o estado atual do projeto, decisões, blockers, lições aprendidas e TODOs.

**Última atualização**: 2026-05-10

---

## 📊 Status Atual

**Versão**: v0.1.0  
**Fase**: Concluída - Base funcional implementada  
**Branch ativa**: main  

### Resumo

Projeto focado em integração **RD Station Conversas** (Tallos), com **Clean Architecture**, cliente HTTP assíncrono, JWT, endpoints `/v1/rd-conversas`, health e métricas.

---

## 🎯 TODOs Ativos

### Prioridade Alta
- [ ] Criar exemplos de integração com API real (substituir mocks)
- [x] Adicionar variáveis de ambiente para API externa no .env.example
- [ ] Documentar processo de onboarding para novos desenvolvedores

### Prioridade Média
- [ ] Adicionar mais testes de integração
- [ ] Melhorar cobertura de testes (atual: ~70%, meta: >80%)
- [ ] Criar guia de troubleshooting

### Prioridade Baixa
- [ ] Adicionar badges ao README (build status, coverage, etc.)
- [ ] Criar CHANGELOG.md
- [ ] Adicionar exemplos de uso em diferentes linguagens (curl, Python, JS)

---

## 🧠 Decisões Arquiteturais

### [2026-05-10] Remoção do domínio de exemplo `items`

**Contexto**: CRUD de `items` era template genérico; o produto útil é RD Conversas + health/métricas.

**Decisão**: Removidos `routes/items`, `ItemService`, schemas `Item*`, dependências e testes associados. Mantidos `ExternalAPIClient` (camada reutilizável) e testes `test_client.py`.

**Consequências**:
- ✅ Superfície da API alinhada ao escopo real
- ⚠️ Documentação em `.specs/codebase/*` pode ainda citar `items` até revisão gradual

---

### [2026-05-10] TLS configurável para clientes httpx (ambiente corporativo)

**Contexto**: Notebooks com VPN/firewall e inspeção SSL exigem confiar em CA corporativa ou, em último caso, desativar verificação só em dev.

**Decisão**: Novas variáveis `HTTP_SSL_VERIFY` e `HTTP_SSL_CA_BUNDLE` em `Settings`, propriedade `http_verify` (valor do parâmetro `verify` do httpx), aplicada em `ExternalAPIClient` e `RDConversasClient`.

**Consequências**:
- ✅ Integração com proxy SSL sem alterar código
- ⚠️ `HTTP_SSL_VERIFY=false` é inseguro — apenas desenvolvimento

---

### [2026-03-22] Clean Architecture com 5 Camadas

**Contexto**: Necessidade de estrutura escalável e manutenível.

**Decisão**: Implementar Clean Architecture com camadas bem definidas:
- API Layer (FastAPI endpoints)
- Services Layer (lógica de negócio)
- Clients Layer (integração externa)
- Models Layer (Pydantic schemas)
- Core Layer (config, auth, constants)

**Razão**: 
- Separação clara de responsabilidades
- Facilita testes (cada camada pode ser testada isoladamente)
- Permite substituição de implementações sem impactar outras camadas
- Padrão conhecido e bem documentado

**Consequências**:
- ✅ Código mais organizado e manutenível
- ✅ Testes mais fáceis de escrever
- ⚠️ Mais arquivos e boilerplate inicial
- ⚠️ Curva de aprendizado para novos desenvolvedores

---

### [2026-03-22] Async/Await para Todas Operações I/O

**Contexto**: Necessidade de performance e escalabilidade.

**Decisão**: Usar async/await em todas as operações I/O (HTTP, futuro DB).

**Razão**:
- FastAPI é async-first
- httpx suporta async nativamente
- Melhor throughput com concorrência
- Preparado para alta carga

**Consequências**:
- ✅ Performance superior em I/O bound operations
- ✅ Melhor uso de recursos
- ⚠️ Complexidade adicional (async context managers, etc.)
- ⚠️ Necessário cuidado com blocking operations

---

### [2026-03-22] Pydantic para Validação e Configuração

**Contexto**: Necessidade de type safety e validação robusta.

**Decisão**: Usar Pydantic v2 para:
- Schemas de request/response
- Configurações (pydantic-settings)
- Validação de dados

**Razão**:
- Integração nativa com FastAPI
- Validação em runtime
- Type hints completos
- Performance (Pydantic v2 usa Rust)
- Geração automática de JSON Schema

**Consequências**:
- ✅ Validação automática e robusta
- ✅ Documentação automática (Swagger)
- ✅ Type safety completo
- ⚠️ Curva de aprendizado para Pydantic v2 (mudanças da v1)

---

### [2026-03-22] JWT Manager com Cache e Renovação Automática

**Contexto**: Necessidade de gerenciar tokens JWT de forma transparente.

**Decisão**: Implementar JWTManager com:
- Cache de token em memória
- Verificação de expiração antes de cada uso
- Renovação automática quando expirado

**Razão**:
- Transparente para o resto da aplicação
- Evita requisições desnecessárias
- Reduz chance de falhas por token expirado

**Consequências**:
- ✅ Gerenciamento automático de tokens
- ✅ Menos código repetido
- ⚠️ Token em memória (não persiste entre restarts)
- ⚠️ Não suporta múltiplos tokens simultâneos (futuro: adicionar cache por chave)

---

## 🚧 Blockers Ativos

Nenhum blocker ativo no momento.

---

## 🚧 Blockers Resolvidos

### [2026-03-22] ~~Decisão sobre estrutura de testes~~

**Blocker**: Incerteza sobre organização de testes (espelhar estrutura app/ ou agrupar por tipo).

**Resolução**: Decidido espelhar estrutura de `app/` para facilitar localização.
- `tests/test_auth.py` → testa `app/core/auth.py`
- `tests/test_client.py` → testa `app/clients/api_client.py`
- `tests/test_endpoints.py` → testa `GET /`, `/health`, `/metrics`

---

## 💡 Lições Aprendidas

### [2026-03-22] Pydantic Settings Simplifica Configuração

**Lição**: Usar `pydantic-settings` eliminou muito boilerplate de carregamento de .env.

**Aplicação futura**: 
- Sempre usar pydantic-settings para configuração
- Definir valores default sensatos
- Documentar cada field com description

---

### [2026-03-22] FastAPI Depends Facilita Testes

**Lição**: Dependency injection do FastAPI permite facilmente mockar dependências em testes.

**Aplicação futura**:
- Sempre usar Depends para serviços e clientes
- Evitar instanciar dependências diretamente nos endpoints
- Criar fixtures pytest para dependências comuns

---

### [2026-03-22] Type Hints Completos Previnem Bugs

**Lição**: Type hints completos + mypy em strict mode pegaram vários bugs antes de runtime.

**Aplicação futura**:
- Manter type hints em 100% do código
- Rodar mypy em CI (futuro)
- Usar type: ignore apenas quando absolutamente necessário (e documentar porquê)

---

## 🎨 Ideias Deferidas

### Cache de Respostas da API Externa

**Ideia**: Implementar cache (Redis) para respostas da API externa.

**Razão para deferir**: 
- Adiciona complexidade (dependência Redis)
- v0.1.0 foca em base sólida
- Pode ser adicionado em v0.3.0 (Milestone 2)

**Quando reconsiderar**: Quando performance se tornar gargalo ou quando API externa tiver rate limits agressivos.

---

### GraphQL API

**Ideia**: Oferecer GraphQL como alternativa ao REST.

**Razão para deferir**:
- REST é suficiente para casos de uso atuais
- GraphQL adiciona complexidade significativa
- Poucos clientes se beneficiariam

**Quando reconsiderar**: Se múltiplos clientes precisarem de queries flexíveis ou se houver over-fetching significativo.

---

### Background Jobs (Celery)

**Ideia**: Adicionar suporte a jobs assíncronos em background.

**Razão para deferir**:
- Não há necessidade atual de processamento em background
- Adiciona dependência (Redis/RabbitMQ)
- Aumenta complexidade operacional

**Quando reconsiderar**: Quando houver operações que levam >30s ou que precisam ser agendadas.

---

## 📝 Notas de Sessão

### Sessão 2026-03-23

**Objetivo**: Adicionar documentação da API RD Station Conversas v2 usando Context7 MCP.

**Atividades**:
- ✅ Consultada documentação oficial via Context7 MCP
- ✅ Criado documento de referência `references/rd-station-conversas-api.md`
- ✅ Documentados todos os endpoints principais (Contatos, Mensagens, Templates, etc.)
- ✅ Adicionadas sugestões de implementação (models, client, service)
- ✅ Atualizado STATE.md

**Observações**:
- Context7 MCP funcionou perfeitamente para consultar documentação externa
- API RD Station Conversas v2 tem estrutura similar à API atual do projeto
- Próximos passos: implementar integração com RD Conversas seguindo Clean Architecture

---

### Sessão 2026-03-22

**Objetivo**: Estruturar documentação do projeto com tlc-spec-driven e docs-writer.

**Atividades**:
- Criada estrutura `.specs/` completa
- Criados documentos de projeto (PROJECT.md, ROADMAP.md, STATE.md)
- Próximo: criar documentos de codebase (brownfield analysis)
- Próximo: criar AGENTS.md com regras e padrões

**Observações**:
- Projeto já está bem estruturado e documentado
- Documentação existente (README, CONTRIBUTING, DOCS_STANDARD) está de alta qualidade
- Foco em adicionar camada de especificação e governança

---

## 🎯 Preferências

Nenhuma preferência de modelo registrada ainda.

---

## 📚 Referências Úteis

### Documentação Técnica
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [httpx Documentation](https://www.python-httpx.org/)
- [pytest Documentation](https://docs.pytest.org/)
- [Clean Architecture (Uncle Bob)](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)

### APIs Externas
- [RD Station Conversas API v2](https://developers.rdstation.com/reference/conversas-v2-introduction) - Documentação oficial
- [RD Station Developer Portal](https://developers.rdstation.com/) - Portal de desenvolvedores
- Ver também: `references/rd-station-conversas-api.md` (documentação local)
