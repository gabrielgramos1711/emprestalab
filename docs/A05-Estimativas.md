# A05 · Estimativas (PERT)

Fórmula: E = (O + 4M + P) / 6, em horas. O = otimista, M = mais provável, P = pessimista.

| Atividade | O | M | P | E (h) |
|---|---|---|---|---|
| Ambiente (Python, venv) | 0,5 | 1 | 3 | 1,25 |
| TAP, partes interessadas, EAP | 1 | 2 | 3 | 2,00 |
| Backlog e BPMN | 1 | 2 | 4 | 2,17 |
| Modelo de dados e UML | 1 | 2 | 3 | 2,00 |
| Implementação do MVP | 3 | 5 | 8 | 5,17 |
| Testes e pipeline | 1 | 2 | 4 | 2,17 |
| Artefatos de gestão restantes | 2 | 3 | 5 | 3,17 |
| Encerramento (release, ADRs, fichas) | 2 | 3 | 5 | 3,17 |
| Ensaio da defesa | 1 | 1,5 | 2 | 1,50 |
| **Total** | | | | **22,6 h** |

A estimativa pessimista de ambiente e implementação foi alta porque o executor tem pouca experiência com Python/Flask (ver risco R01).
