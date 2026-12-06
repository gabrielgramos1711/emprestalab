# UML e modelo de dados

## Casos de uso (ator: Administrador)
```mermaid
flowchart LR
  A((Administrador)) --> UC1[Fazer login]
  A --> UC2[Cadastrar equipamento]
  A --> UC3[Registrar empréstimo]
  A --> UC4[Registrar devolução]
  A --> UC5[Consultar painel]
  UC3 -.inclui.-> V1[Validar disponibilidade RN01]
  UC3 -.inclui.-> V2[Validar prazo RN02]
  UC5 -.inclui.-> V3[Calcular atraso RN03]
```

## Diagrama de classes
```mermaid
classDiagram
  class Usuario {
    +int id
    +string login
    +string senha_hash
    +string nome
  }
  class Equipamento {
    +int id
    +string codigo
    +string nome
    +string situacao
  }
  class Emprestimo {
    +int id
    +string pessoa
    +date data_saida
    +date prazo
    +date devolvido_em
  }
  Equipamento "1" --> "0..*" Emprestimo : possui
```

## Modelo de dados (ER)
```mermaid
erDiagram
  EQUIPAMENTOS ||--o{ EMPRESTIMOS : "é emprestado em"
  EQUIPAMENTOS { int id PK  string codigo UK  string nome  string situacao }
  EMPRESTIMOS { int id PK  int equipamento_id FK  string pessoa  date data_saida  date prazo  date devolvido_em }
  USUARIOS { int id PK  string login UK  string senha_hash  string nome }
```
O status **atrasado** não é gravado: é calculado pela função `situacao_emprestimo` (RN03), comparando o prazo com a data de hoje.

## Diagrama de sequência: registrar empréstimo
```mermaid
sequenceDiagram
  actor Adm as Administrador
  participant App as app.py
  participant R as regras.py
  participant DB as SQLite
  Adm->>App: POST /emprestimos/novo
  App->>DB: buscar equipamento
  App->>R: validar_disponibilidade (RN01)
  App->>R: validar_prazo (RN02)
  App->>DB: inserir empréstimo, equipamento = emprestado
  App-->>Adm: "Empréstimo registrado"
```

## Protótipo
As telas reais do sistema (prints em `docs/prints/`) servem de protótipo: login, painel, equipamentos, empréstimos e formulários.
