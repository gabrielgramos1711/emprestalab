# Jornada U1 a U7 e matriz de rastreabilidade

## Linha do tempo
| Data | O que aconteceu | Evidência |
|---|---|---|
| 04/12/2026 | Escolha da opção B e do tema (empréstimo de equipamentos); TAP, partes interessadas, EAP e backlog | `docs/A01-TAP.md`, `docs/A03-EAP.md`, `docs/Backlog-MoSCoW.md` |
| 05/12/2026 | Ambiente Python configurado; MVP rodando localmente; testes passando | prints 01 a 11 |
| 06/12/2026 | Repositório no GitHub, pipeline, BPMN, Trello, cobertura, issues, release e artefatos de gestão | commits e PRs, prints 12 a 18, `docs/` |
| 07/12/2026 | Entrega e defesa | `docs/Roteiro-Defesa.md` |

## Jornada: do problema ao sistema
Cada etapa produz um artefato que alimenta a seguinte.

| Unidade | Pergunta | Artefato | Evidência | Alimenta |
|---|---|---|---|---|
| U1 Visão geral | Qual é o problema e o que é qualidade aqui? | Justificativa, objetivo SMART e partes interessadas | `docs/A01-TAP.md`, `docs/A02-Partes-Interessadas.md` | O processo a modelar (U2) |
| U2 Processos | Como o empréstimo acontece hoje e como deve acontecer? | BPMN com gateways RN01, RN02 e RN03 | `docs/BPMN-Emprestimo.*`, `prints/14-bpmn.png` | Os requisitos RF03 a RF06 (U3) |
| U3 Requisitos | O que o sistema deve fazer, em que ordem? | Backlog MoSCoW, histórias de usuário e quadro Trello | `docs/Backlog-MoSCoW.md`, `docs/Historias-de-Usuario.md`, `prints/13-trello.png` | Arquitetura e modelo de dados (U4) |
| U4 Projeto | Como organizar o sistema? | Arquitetura, modelo de dados, UML e ADRs | `docs/Arquitetura.md`, `docs/UML-Modelo-de-Dados.md`, `docs/adr/` | O código (U5) |
| U5 Implementação | Como construir e versionar? | Código Flask + SQLite, branches e PRs | `app.py`, `regras.py`, `db.py`, histórico do GitHub | Os testes (U6) |
| U6 Testes | Como provar que funciona? | 14 testes, pipeline e cobertura de 92% | `tests/`, `.github/workflows/testes.yml`, `prints/11`, `15`, `16` | A release (U7) |
| U7 Sustentação | Como outra pessoa continua? | Release v1.0, README, roteiro de retomada, aceite e lições | `README.md`, `docs/Roteiro-Retomada.md`, `docs/A11-Aceite.md`, `docs/A12-Licoes-Aprendidas.md` | Próximo ciclo (RF07 a RF09) |

## Matriz de rastreabilidade
Problema → requisito → regra → implementação → teste → cartão → evidência.

| Requisito | Regra | Implementação | Teste automatizado | Cartão Trello | Print |
|---|---|---|---|---|---|
| RF01 Login | | `app.py` rota `/login` | `test_painel_exige_login` | RF01 | 01, 02 |
| RF02 Cadastrar equipamento | | `app.py` rota `/equipamentos/novo` | `test_cadastrar_equipamento` | RF02 | 03 |
| RF03 Registrar empréstimo | RN01, RN02 | `app.py` rota `/emprestimos/novo`; `regras.validar_disponibilidade`, `regras.validar_prazo` | `test_emprestimo_valido`, `test_rn01_nao_emprestar_duas_vezes`, `test_rn02_prazo_antes_da_saida` | RF03 | 04, 05, 06 |
| RF04 Registrar devolução | | `app.py` rota `/emprestimos/<id>/devolver` | `test_devolucao_libera_equipamento` | RF04 | 08, 09 |
| RF05 Marcar atrasado | RN03 | `regras.situacao_emprestimo` | `test_rn03_no_prazo_fica_emprestado`, `test_rn03_vencido_fica_atrasado`, `test_rn03_devolvido_nunca_e_atrasado` | RF05 | 07 |
| RF06 Painel | RN03 | `app.py` rota `/`; `templates/painel.html` | `test_rn03_atrasado_aparece_no_painel` | RF06 | 02, 10 |
| RF07, RF08 | | não implementados (Should) | | RF07, RF08 | issues |
