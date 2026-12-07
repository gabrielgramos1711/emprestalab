# Histórias de usuário e critérios de aceitação

Formato: Como [papel], quero [ação], para [benefício]. Critérios em Dado / Quando / Então. As mensagens citadas são as do sistema.

## RF01 · Login
Como administrador do laboratório, quero entrar com usuário e senha, para que só eu altere os empréstimos.
- Dado um usuário válido, quando informo usuário e senha corretos, então vejo o Painel.
- Dado qualquer usuário, quando informo credenciais erradas, então vejo "Usuário ou senha inválidos.".
- Dado que não estou logado, quando abro o Painel, então sou levado ao login.

## RF02 · Cadastrar equipamento
Como administrador, quero cadastrar equipamentos com código e nome, para saber o que o laboratório possui.
- Dado código e nome preenchidos, quando salvo, então vejo "Equipamento cadastrado." e o item aparece como disponível.
- Dado um código já existente, quando salvo, então vejo "Já existe um equipamento com esse código.".
- Dado código ou nome em branco, quando salvo, então vejo "Informe código e nome.".

## RF03 · Registrar empréstimo (RN01 e RN02)
Como administrador, quero registrar a saída de um equipamento com pessoa e prazo, para saber quem está com ele.
- Dado um equipamento disponível e datas válidas, quando registro, então vejo "Empréstimo registrado." e o equipamento passa a emprestado.
- Dado um equipamento emprestado, então ele não aparece na lista da tela de empréstimo (RN01); se a requisição for forçada, o sistema responde "Este equipamento já está emprestado.".
- Dado um prazo anterior à data de saída, quando registro, então vejo "O prazo de devolução não pode ser anterior à data de saída." (RN02).

## RF04 · Registrar devolução
Como administrador, quero registrar a devolução, para liberar o equipamento para novo uso.
- Dado um empréstimo em aberto, quando clico em Devolver, então vejo "Devolução registrada." e a situação vira devolvido.
- Dado um equipamento devolvido, então ele volta a aparecer como disponível e pode ser emprestado de novo.

## RF05 · Marcar atrasado (RN03)
Como administrador, quero que o sistema identifique empréstimos vencidos, para cobrar a devolução.
- Dado um empréstimo não devolvido com prazo anterior à data de hoje, então a situação é atrasado.
- Dado um empréstimo devolvido, então ele nunca é atrasado, mesmo que a devolução tenha sido depois do prazo.
- A situação atrasado é calculada na hora, não gravada no banco.

## RF06 · Painel
Como administrador, quero ver num só lugar o que está emprestado e atrasado, para agir rápido.
- Dado empréstimos em andamento, quando abro o Painel, então vejo os totais de equipamentos, emprestados e atrasados.
- Dado empréstimos atrasados, então eles aparecem na seção Atrasados; sem atrasos, vejo "Nenhum empréstimo atrasado.".

## Próximo ciclo (fora do MVP)
- RF07 · Editar e excluir equipamento sem empréstimo ativo.
- RF08 · Buscar por código ou nome e filtrar por situação.
