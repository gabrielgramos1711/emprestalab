# Arquitetura

Aplicação web monolítica em camadas simples, executada localmente.

```mermaid
flowchart LR
  N[Navegador] -->|HTTP| R[app.py<br/>rotas e sessão]
  R --> T[templates/ + static/<br/>telas Jinja e CSS]
  R --> G[regras.py<br/>RN01, RN02, RN03]
  R --> B[db.py<br/>acesso ao SQLite]
  B --> S[(emprestalab.db)]
  X[tests/ pytest] -.testa.-> R
  X -.testa.-> G
  C[GitHub Actions] -.roda.-> X
```

| Camada | Arquivo | Responsabilidade |
|---|---|---|
| Apresentação | `templates/`, `static/style.css` | Telas de login, painel, equipamentos e empréstimos |
| Controle | `app.py` | Rotas, sessão, mensagens e chamada das regras |
| Regras de negócio | `regras.py` | RN01, RN02 e RN03 como funções puras |
| Dados | `db.py` | Esquema SQLite, conexão e usuário inicial |
| Testes | `tests/` | 14 testes (cobertura de 92%) |

## Mapa de telas
```mermaid
flowchart LR
  L[Login] --> P[Painel]
  P --> E[Equipamentos]
  P --> M[Empréstimos]
  E --> EN[Novo equipamento]
  M --> MN[Novo empréstimo]
  M --> D[Devolver]
```

| Tela | Requisitos |
|---|---|
| Login | RF01 |
| Equipamentos e novo equipamento | RF02 |
| Novo empréstimo | RF03 (RN01, RN02) |
| Empréstimos e devolver | RF04, RF05 (RN03) |
| Painel | RF06 (RN03) |

## Decisões
- Flask: ADR-001 · SQLite sem ORM: ADR-002 · regras isoladas: ADR-003 · sessão simples: ADR-004 · abordagem híbrida: ADR-005 (`docs/adr/`).

## Limitações conhecidas
Um único perfil, `SECRET_KEY` e senha inicial fixas no código (issue aberta), sem edição de equipamentos.
