# Roteiro de defesa (5 a 7 minutos)

1. **Problema:** laboratórios controlam empréstimos em papel; ninguém sabe o que está atrasado.
2. **Jornada:** TAP, backlog MoSCoW, BPMN, UML, código, testes, release. Mostrar que cada requisito liga a uma regra e a um teste (tabela do backlog).
3. **Demonstração ao vivo:** cadastrar equipamento, emprestar, tentar emprestar de novo (RN01), prazo inválido (RN02), atrasado no Painel (RN03), devolver.
4. **Código:** abrir `regras.py` e explicar as 3 funções; mostrar `tests/`.
5. **Gestão:** Kanban atualizado, cronograma, riscos (R03 ocorreu), lições aprendidas.
6. **Pipeline:** GitHub Actions rodando os testes.

## Perguntas prováveis
- Por que Flask e SQLite? (ADR-001 e ADR-002)
- Onde fica a regra de atraso? (`situacao_emprestimo`, calculada na hora, não gravada)
- O que você faria com mais tempo? (RF07 a RF09, ver retomada)
- O que deu errado? (ambiente Python e PowerShell, ver lições aprendidas)
- Como o sistema impede emprestar duas vezes? (`validar_disponibilidade`)
