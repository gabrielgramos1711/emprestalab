# EmprestaLab

Sistema web para controle de empréstimo de equipamentos de laboratório (notebooks, projetores, cabos).
Projeto Integrador (opção B), CEUB, Engenharia de Software. Autor: Gabriel Gonçalves Ramos.

## O que faz
- Cadastro de equipamentos
- Registro de empréstimos e devoluções
- Painel com emprestados e atrasados
- Regras: RN01 (não emprestar duas vezes), RN02 (prazo não anterior à saída), RN03 (vencido e não devolvido = atrasado)

## Como rodar
```
python -m venv venv
venv\Scripts\Activate.ps1        # Windows PowerShell
pip install -r requirements.txt
python app.py
```
Abra http://127.0.0.1:5000 e entre com `admin` / `Admin@123`.

## Testes
```
pytest -v
```
Os testes também rodam no GitHub Actions (`.github/workflows/testes.yml`).

## Estrutura
- `app.py` rotas e telas
- `regras.py` regras de negócio (RN01 a RN03)
- `db.py` banco SQLite
- `templates/`, `static/` páginas e estilo
- `tests/` testes automatizados
- `docs/` TAP, EAP, backlog, cronograma, RACI, riscos, BPMN, UML, ADRs, roteiros
