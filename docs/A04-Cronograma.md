# A04 · Cronograma e caminho crítico

O projeto roda em **dias corridos**, porque inclui sábado e domingo. Término = início + duração − 1.

| ID | Atividade | Pacote EAP | Predecessora | Início | Duração (dias) | Término | Status |
|---|---|---|---|---|---|---|---|
| A | Planejamento: TAP, EAP e backlog MoSCoW | 1.1 · 2 | — | 04/12 | 1 | 04/12 | Concluída |
| B | Implementar o MVP (RF01 a RF06) e as regras RN01 a RN03 | 4 · 4.1 | A | 05/12 | 1 | 05/12 | Concluída |
| C | Testes pytest, GitHub Actions e cobertura | 5 | B | 05/12 | 1 | 05/12 | Concluída |
| D | BPMN, UML e artefatos de gestão A01 a A12 | 1.1 · 2 · 3 | A | 06/12 | 1 | 06/12 | Em andamento |
| E | Issues, release v1.0, README e ensaio da defesa | 5 · 6 | C, D | 06/12 | 2 | 07/12 | Em andamento |
| F | Entrega e defesa (marco) | 7 | E | 07/12 | 1 | 07/12 | A fazer |

## Caminho crítico
**A → B → C → E → F** (4 dias corridos, sem folga). A atividade D corre em paralelo a B e C e tem folga. O gráfico de barras está em `docs/gestao/Kit_Artefatos_EmprestaLab.xlsx` (aba A04).
