# EmprestaLab

Sistema web para controle de empréstimo de equipamentos de laboratório (notebooks, projetores, cabos).
Projeto Integrador (opção B, individual), CEUB, Engenharia de Software, Prof. Uender Amaral.
Autor: Gabriel Gonçalves Ramos · Versão: v1.0 (ver Releases)

## O que faz
- Login do administrador
- Cadastro de equipamentos
- Registro de empréstimos e devoluções
- Painel com equipamentos emprestados e atrasados
- Regras: **RN01** não emprestar um equipamento já emprestado · **RN02** prazo não anterior à saída · **RN03** vencido e não devolvido = atrasado

## Requisitos
Python 3.10 ou superior (testado com 3.12 e 3.14) e Git.

## Como rodar
Na pasta do projeto:

**Windows (PowerShell)**
```
python -m venv venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```
Se `python` não for reconhecido, use `py` no lugar.

**macOS ou Linux**
```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Abra http://127.0.0.1:5000 e entre com `admin` / `Admin@123` (credencial de demonstração).

## Testes e cobertura
```
pytest -v --cov=app --cov=regras --cov=db --cov-report=term-missing
```
14 testes, cobertura de 92%. Rodam também no GitHub Actions (`.github/workflows/testes.yml`).

## Estrutura
- `app.py` rotas e telas · `regras.py` regras RN01 a RN03 · `db.py` banco SQLite
- `templates/`, `static/` páginas e estilo · `tests/` testes automatizados
- `docs/` documentação (índice abaixo) · `docs/gestao/` Kit de Artefatos (XLSX)

## Documentação (`docs/`)
- Checklist dos critérios de avaliação: `Checklist-Criterios.md`
- Jornada e rastreabilidade: `Jornada-e-Rastreabilidade.md`
- Gestão: `A01` a `A12`, `gestao/Kit_Artefatos_EmprestaLab.xlsx`
- Processo e requisitos: `BPMN-Emprestimo.*`, `Backlog-MoSCoW.md`, `Historias-de-Usuario.md`
- Projeto: `Arquitetura.md`, `UML-Modelo-de-Dados.md`, `adr/`
- Encerramento: `Roteiro-Retomada.md`, `Roteiro-Defesa.md`
- Evidências: `prints/`

## Limitações conhecidas
Um único perfil de usuário; `SECRET_KEY` e senha inicial fixas no código (issue aberta); sem edição de equipamentos (RF07) e sem busca (RF08).
