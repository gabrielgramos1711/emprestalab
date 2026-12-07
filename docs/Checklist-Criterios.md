# Checklist de critérios · EmprestaLab

Projeto Integrador (opção B, individual) · Gabriel Gonçalves Ramos · Engenharia de Software, CEUB · Prof. Uender Amaral
Repositório: https://github.com/gabrielgramos1711/emprestalab · Data-base: 06/12/2026

Legenda: ✅ feito e com evidência · 🆕 criado na revisão final (precisa estar no repositório) · ⬜ depende de ação do autor · ❌ bloqueado (falta o Caderno de Dinâmicas)

## 1. Jornada evidenciada (6 pts)
Excelente: jornada completa e rastreável, cada etapa com artefato ligado à seguinte (Fichas 1 e 3).
- ✅ Problema e justificativa: `docs/A01-TAP.md`
- 🆕 Linha do tempo U1 a U7 e matriz de rastreabilidade: `docs/Jornada-e-Rastreabilidade.md`
- ✅ Cada requisito liga a regra e a teste: `docs/Backlog-MoSCoW.md`
- ❌ Ficha 1 (linha do tempo) e Ficha 3 (matriz) do Caderno de Dinâmicas: o arquivo ainda não foi localizado
- **Melhorar:** transcrever o conteúdo de `Jornada-e-Rastreabilidade.md` para as Fichas 1 e 3 quando o Caderno chegar.

## 2. Processo e requisitos (6 pts)
Excelente: BPMN, modelo de desenvolvimento justificado e backlog priorizado com MoSCoW.
- ✅ BPMN: `docs/BPMN-Emprestimo.md`, `docs/BPMN-Emprestimo.drawio`, `docs/prints/14-bpmn.png` (draw.io, ferramenta "ou similar")
- ✅ Backlog MoSCoW (RF01 a RF10): `docs/Backlog-MoSCoW.md` e quadro Trello (`docs/prints/13-trello.png`)
- 🆕 Histórias de usuário com critérios de aceitação: `docs/Historias-de-Usuario.md`
- 🆕 Modelo de desenvolvimento justificado: `docs/adr/ADR-005-Abordagem-Hibrida.md`

## 3. Projeto do sistema (4 pts)
Excelente: arquitetura justificada, modelo de dados, UML e protótipo coerentes com os requisitos.
- ✅ Modelo de dados e UML (casos de uso, classes, sequência): `docs/UML-Modelo-de-Dados.md`
- ✅ Decisões de arquitetura: `docs/adr/ADR-001` a `ADR-004`
- 🆕 Visão de arquitetura e mapa de telas: `docs/Arquitetura.md`
- ⬜ Protótipo de interface: as telas reais (`docs/prints/01` a `10`) fazem o papel de protótipo, mas não houve wireframe anterior ao código. **Melhorar:** desenhar 3 wireframes (login, painel, empréstimo) no draw.io ou no Miro e salvar em `docs/prints/`.

## 4. Ambiente, implementação e versionamento (6 pts)
Excelente: ambiente reproduzível por terceiros, histórico de commits, branches e pull requests, MVP funcionando.
- ✅ Repositório público no GitHub com commits e branches
- ✅ Pull requests mesclados (conferir a lista em Pull requests > Closed)
- ✅ MVP funcionando: login, equipamentos, empréstimos, devolução e painel (prints 01 a 10)
- ✅ `requirements.txt` e passo a passo no README
- 🆕 README com instruções para Windows, macOS e Linux
- **Melhorar:** pedir a uma pessoa de fora para seguir o README em uma pasta limpa (serve também ao critério 7).

## 5. Qualidade e testes (4 pts)
Excelente: suíte passando no pipeline, cobertura medida e defeitos registrados como issues.
- ✅ 14 testes pytest passando no GitHub Actions
- ✅ Cobertura medida com pytest-cov: 92% (`docs/prints/15` e `16`)
- ⬜ Issues registradas no GitHub (SECRET_KEY e senha padrão, RF07, RF08) e print `17-issues.png`

## 6. Gerenciamento do Projeto Integrador (8 pts)
Excelente: plano A01 a A12, caminho crítico, riscos com responsável e indicador, burndown ou valor agregado, quadro coerente com o repositório e abordagem justificada.
- ✅ A01 a A07, A09, A11 e A12 em `docs/`
- 🆕 A08 (comunicação) e A10 (mudanças): `docs/A08-Comunicacao.md`, `docs/A10-Mudancas.md`
- 🆕 Kit de Artefatos (XLSX) preenchido: `docs/gestao/Kit_Artefatos_EmprestaLab.xlsx`
- ✅ Caminho crítico: A → B → C → E → F (A04)
- 🆕 Riscos com dono e indicador (A07)
- ⬜ Valor agregado (A09 do kit): faltam as horas reais (VA e CR), células amarelas
- ✅ Quadro Kanban (Trello) com RF01 a RF06 em Feito
- 🆕 Abordagem justificada: ADR-005

## 7. Sustentação e encerramento (2 pts)
Excelente: release rastreável, README, ADRs, roteiro de retomada, aceite e lições aprendidas (Fichas 4, 8 e 10).
- ✅ README, 4 ADRs (mais o ADR-005), `docs/Roteiro-Retomada.md`, A11 e A12
- ⬜ Release v1.0 publicada no GitHub (tag) e print `18-release.png`
- ❌ Fichas 4, 8 e 10

## 8. Apresentação e defesa (4 pts)
Excelente: todos respondem sobre qualquer parte, citando autor e obra (Fichas 5 e 6).
- ✅ Roteiro de defesa: `docs/Roteiro-Defesa.md`
- ⬜ Ensaio em voz alta: explicar `regras.py`, `app.py`, o BPMN e a matriz de rastreabilidade
- ⬜ Citar autor e obra nas decisões: Sommerville, *Engenharia de Software*, 10. ed., cap. 22 a 25 (riscos, cronograma, estimativas, mudanças, lançamentos)
- ❌ Fichas 5 e 6

## Pendências antes de enviar
1. ⬜ Obter o Caderno de Dinâmicas e preencher as Fichas 1 a 10 (bloqueia partes dos critérios 1, 7 e 8)
2. ⬜ Abrir as 3 issues e publicar a release v1.0
3. ⬜ Preencher VA e CR na aba A09 do kit (horas reais)
4. ⬜ Conferir que A09 e A11 em Markdown não têm campos `[preencher]` ou `[confirmar]`
5. ⬜ Ensaiar a defesa
