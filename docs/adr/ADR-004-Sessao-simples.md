# ADR-004 · Login por sessão do Flask, com hash de senha

**Contexto:** apenas um perfil (administrador) no MVP.
**Decisão:** `session` do Flask e `werkzeug.security` para o hash da senha, sem Flask-Login.
**Consequências:** menos dependências; para vários perfis será preciso criar controle de permissões.
**Pendência de segurança:** trocar a `SECRET_KEY` e a senha padrão `Admin@123` antes de qualquer uso real.
