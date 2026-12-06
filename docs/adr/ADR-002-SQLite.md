# ADR-002 · SQLite com o módulo `sqlite3` da biblioteca padrão

**Contexto:** precisa de banco local, sem servidor e com poucas dependências.
**Decisão:** SQLite, acessado com `sqlite3` direto, sem ORM.
**Alternativas:** Flask-SQLAlchemy (mais abstração, mais dependências), PostgreSQL (exige servidor).
**Consequências:** instalação simples; SQL escrito à mão; troca de banco no futuro exige reescrever as consultas.
