# A04 · Cronograma e caminho crítico

| # | Atividade | Dia | Predecessora |
|---|---|---|---|
| 1 | Preparar ambiente (Python, venv, Flask) | Sex 04/12 | |
| 2 | TAP, partes interessadas, EAP | Sex 04/12 | |
| 3 | Backlog MoSCoW e BPMN | Sex 04/12 | 2 |
| 4 | Modelo de dados e UML | Sáb 05/12 | 3 |
| 5 | Implementar MVP (RF01 a RF06) | Sáb 05/12 | 1, 4 |
| 6 | Testes pytest e GitHub Actions | Sáb 05/12 | 5 |
| 7 | Artefatos de gestão (A04 a A12) | Dom 06/12 | 3 |
| 8 | Release v1.0, README, ADRs, retomada | Dom 06/12 | 6 |
| 9 | Fichas 1 a 10 | Dom 06/12 | 8 |
| 10 | Ensaio da defesa | Dom 06/12 | 9 |
| 11 | Entrega e defesa | Seg 07/12 | 10 |

## Caminho crítico
**1 → 5 → 6 → 8 → 9 → 10 → 11.** Qualquer atraso no ambiente ou na implementação empurra tudo, porque não há folga. As atividades 2, 3, 4 e 7 têm folga, pois são documentos que podem ser feitos em paralelo à implementação.
