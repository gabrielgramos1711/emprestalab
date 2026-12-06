# Backlog priorizado (MoSCoW)

| ID | Requisito | Prioridade | Regra | Teste |
|---|---|---|---|---|
| RF01 | Login do administrador | Must | | test_painel_exige_login |
| RF02 | Cadastrar equipamento | Must | | test_cadastrar_equipamento |
| RF03 | Registrar empréstimo | Must | RN01, RN02 | test_emprestimo_valido, test_rn01_*, test_rn02_* |
| RF04 | Registrar devolução | Must | | test_devolucao_libera_equipamento |
| RF05 | Marcar empréstimo como atrasado | Must | RN03 | test_rn03_* |
| RF06 | Painel com emprestados e atrasados | Must | RN03 | test_rn03_atrasado_aparece_no_painel |
| RF07 | Editar/excluir equipamento | Should | | |
| RF08 | Busca e filtro por situação | Should | | |
| RF09 | Perfil "solicitante" | Could | | |
| RF10 | E-mail de cobrança de atrasos | Won't (versão futura) | | |

## Regras de negócio
- **RN01** Equipamento já emprestado não pode ser emprestado de novo.
- **RN02** O prazo de devolução não pode ser anterior à data de saída.
- **RN03** Empréstimo não devolvido com prazo vencido fica atrasado.
