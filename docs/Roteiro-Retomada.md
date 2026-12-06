# Roteiro de retomada

Para quem for continuar o projeto (inclusive o próprio autor, meses depois).

1. Instale Python 3.14 (marque "Add python.exe to PATH").
2. Na pasta do projeto: `python -m venv venv`, ative (`venv\Scripts\Activate.ps1`; se bloquear, `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`), depois `pip install -r requirements.txt`.
3. `python app.py` e acesse http://127.0.0.1:5000 (`admin` / `Admin@123`).
4. `pytest -v` para conferir que tudo passa antes de mexer.
5. Leia nesta ordem: `docs/A01-TAP.md`, `docs/Backlog-MoSCoW.md`, `regras.py`, `app.py`.

## Próximos passos sugeridos
- RF07: editar e excluir equipamento
- RF08: busca e filtro por situação
- RF09: perfil "solicitante"
- Trocar `SECRET_KEY` e a senha padrão
