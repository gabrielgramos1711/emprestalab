def cadastrar(client, codigo="NOTE-001", nome="Notebook"):
    return client.post("/equipamentos/novo",
                       data={"codigo": codigo, "nome": nome},
                       follow_redirects=True)


def emprestar(client, eq_id=1, saida="2026-12-04", prazo="2026-12-10"):
    return client.post("/emprestimos/novo",
                       data={"equipamento_id": eq_id, "pessoa": "Maria",
                             "data_saida": saida, "prazo": prazo},
                       follow_redirects=True)


def test_painel_exige_login(tmp_path):
    from app import create_app
    c = create_app({"DATABASE": str(tmp_path / "x.db"), "TESTING": True}).test_client()
    assert c.get("/").status_code == 302


def test_cadastrar_equipamento(client):
    r = cadastrar(client)
    assert "Equipamento cadastrado" in r.get_data(as_text=True)


def test_emprestimo_valido(client):
    cadastrar(client)
    r = emprestar(client)
    assert "Empréstimo registrado" in r.get_data(as_text=True)


def test_rn01_nao_emprestar_duas_vezes(client):
    cadastrar(client)
    emprestar(client)
    r = emprestar(client)
    assert "já está emprestado" in r.get_data(as_text=True)


def test_rn02_prazo_antes_da_saida(client):
    cadastrar(client)
    r = emprestar(client, saida="2026-12-10", prazo="2026-12-01")
    assert "não pode ser anterior" in r.get_data(as_text=True)


def test_rn03_atrasado_aparece_no_painel(client):
    cadastrar(client)
    emprestar(client, saida="2026-11-20", prazo="2026-12-01")
    html = client.get("/").get_data(as_text=True)
    assert "Nenhum empréstimo atrasado" not in html


def test_devolucao_libera_equipamento(client):
    cadastrar(client)
    emprestar(client)
    client.post("/emprestimos/1/devolver")
    r = emprestar(client)
    assert "Empréstimo registrado" in r.get_data(as_text=True)
