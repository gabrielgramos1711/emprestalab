# BPMN · Processo de empréstimo de equipamento

Para desenhar no Bizagi. Raias (pools/lanes): **Solicitante** e **Administrador (sistema EmprestaLab)**.

1. **Início:** Solicitante precisa de um equipamento.
2. Solicitante pede o equipamento ao administrador.
3. Administrador consulta a disponibilidade no sistema.
4. **Gateway exclusivo, "Equipamento disponível?"**
   - **Não:** informa o solicitante, **fim** (empréstimo negado, RN01).
   - **Sim:** segue.
5. Administrador informa pessoa, data de saída e prazo.
6. **Gateway exclusivo, "Prazo válido?"**
   - **Não (prazo anterior à saída):** sistema recusa, volta ao passo 5 (RN02).
   - **Sim:** segue.
7. Sistema registra o empréstimo e marca o equipamento como **emprestado**.
8. Solicitante usa o equipamento.
9. **Evento intermediário (temporizador):** prazo de devolução chega.
10. **Gateway, "Devolveu no prazo?"**
    - **Não:** sistema marca como **atrasado** e exibe no Painel (RN03); segue para 11.
    - **Sim:** segue para 11.
11. Solicitante devolve o equipamento.
12. Administrador registra a devolução; sistema marca o equipamento como **disponível**.
13. **Fim:** empréstimo encerrado.
## Diagrama
![BPMN do empréstimo](prints/14-bpmn.png)

Diagrama feito no draw.io (diagrams.net) por praticidade, produzindo o mesmo artefato (BPMN 2.0): ver `BPMN-Emprestimo.drawio` e `prints/14-bpmn.png`.
