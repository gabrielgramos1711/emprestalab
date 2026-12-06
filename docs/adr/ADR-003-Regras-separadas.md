# ADR-003 · Regras de negócio isoladas em `regras.py`

**Contexto:** as regras RN01 a RN03 precisam ser testadas e explicadas na defesa.
**Decisão:** funções puras em `regras.py`, sem dependência de Flask ou banco.
**Consequências:** testes rápidos e simples; `app.py` apenas chama as regras.
