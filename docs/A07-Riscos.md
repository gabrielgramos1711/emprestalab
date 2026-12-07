# A07 · Registro de riscos

Exposição = probabilidade × efeito (1 a 3). Nível: Alto ≥ 6, Médio ≥ 3, Baixo < 3.

| ID | Risco (causa → evento → efeito) | Classe | Tipo | P | E | Exp. | Nível | Estratégia | Ação | Dono | Indicador |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Pouca experiência com Flask → código difícil de manter e explicar → MVP incompleto e defesa fraca | Projeto | Pessoas | 3 | 3 | 9 | Alto | Minimizar | Ler e testar cada arquivo antes da defesa; usar o OS/OFB como referência | Gabriel | Mais de uma sessão travada no mesmo erro |
| R2 | Prazo de 4 dias → escopo não cabe → entrega incompleta | Projeto | Estimativa | 3 | 3 | 9 | Alto | Evitar | MVP mínimo e MoSCoW; itens Should/Could/Won't fora do prazo | Gabriel | Atraso no caminho crítico (IDP < 1) |
| R3 | Ambiente Python mal configurado → sistema não roda → tempo perdido | Projeto | Ferramentas | 2 | 3 | 6 | Alto | Contingência | Usar py ou o caminho completo; README com passo a passo | Gabriel | Comando python não reconhecido (ocorreu e foi resolvido) |
| R4 | Pedidos de última hora → escopo cresce → atraso | Projeto | Requisitos | 2 | 2 | 4 | Médio | Evitar | Toda mudança passa pelo A10; RF07 a RF10 fora do MVP | Gabriel | Mudanças sem registro no A10 |
| R5 | Perda de código → retrabalho | Produto | Ferramentas | 1 | 3 | 3 | Médio | Minimizar | Commits frequentes e push no GitHub | Gabriel | Mais de um dia sem commit |
| R6 | Não conseguir explicar o código → nota baixa em apresentação e defesa | Projeto | Pessoas | 2 | 3 | 6 | Alto | Minimizar | Roteiro de defesa e ensaio em voz alta de regras.py e app.py | Gabriel | Perguntas do ensaio sem resposta |
