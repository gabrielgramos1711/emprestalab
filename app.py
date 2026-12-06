"""Sistema de Empréstimo de Equipamentos de Laboratório (EmprestaLab)."""
from datetime import date
from functools import wraps

from flask import (Flask, flash, g, redirect, render_template, request,
                   session, url_for)
from werkzeug.security import check_password_hash

import db
from regras import (RegraDeNegocioErro, situacao_emprestimo,
                    validar_disponibilidade, validar_prazo)


def create_app(config=None):
    app = Flask(__name__)
    app.config.update(SECRET_KEY="troque-esta-chave-em-producao",
                      DATABASE="emprestalab.db")
    if config:
        app.config.update(config)
    db.iniciar_banco(app.config["DATABASE"])

    # ---------- infraestrutura ----------
    def banco():
        if "db" not in g:
            g.db = db.conectar(app.config["DATABASE"])
        return g.db

    @app.teardown_appcontext
    def fechar_banco(_erro):
        conn = g.pop("db", None)
        if conn is not None:
            conn.close()

    def login_obrigatorio(view):
        @wraps(view)
        def embrulho(*args, **kwargs):
            if "usuario" not in session:
                return redirect(url_for("login"))
            return view(*args, **kwargs)
        return embrulho

    def hoje():
        return app.config.get("HOJE") or date.today()

    def listar_emprestimos():
        linhas = banco().execute(
            """SELECT e.*, q.nome AS equipamento, q.codigo
               FROM emprestimos e JOIN equipamentos q ON q.id = e.equipamento_id
               ORDER BY e.id DESC"""
        ).fetchall()
        itens = []
        for l in linhas:
            situacao = situacao_emprestimo(
                date.fromisoformat(l["prazo"]), l["devolvido_em"], hoje())
            itens.append({**dict(l), "situacao": situacao})
        return itens

    # ---------- autenticação ----------
    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            u = banco().execute("SELECT * FROM usuarios WHERE login = ?",
                                (request.form["login"],)).fetchone()
            if u and check_password_hash(u["senha_hash"], request.form["senha"]):
                session["usuario"] = u["nome"]
                return redirect(url_for("painel"))
            flash("Usuário ou senha inválidos.", "erro")
        return render_template("login.html")

    @app.route("/logout")
    def logout():
        session.clear()
        return redirect(url_for("login"))

    # ---------- painel ----------
    @app.route("/")
    @login_obrigatorio
    def painel():
        itens = listar_emprestimos()
        return render_template(
            "painel.html",
            emprestados=[i for i in itens if i["situacao"] == "emprestado"],
            atrasados=[i for i in itens if i["situacao"] == "atrasado"],
            total_equip=banco().execute(
                "SELECT COUNT(*) FROM equipamentos").fetchone()[0],
        )

    # ---------- equipamentos ----------
    @app.route("/equipamentos")
    @login_obrigatorio
    def equipamentos():
        itens = banco().execute(
            "SELECT * FROM equipamentos ORDER BY nome").fetchall()
        return render_template("equipamentos.html", itens=itens)

    @app.route("/equipamentos/novo", methods=["GET", "POST"])
    @login_obrigatorio
    def equipamento_novo():
        if request.method == "POST":
            codigo = request.form["codigo"].strip()
            nome = request.form["nome"].strip()
            if not codigo or not nome:
                flash("Informe código e nome.", "erro")
            else:
                try:
                    banco().execute(
                        "INSERT INTO equipamentos (codigo, nome) VALUES (?, ?)",
                        (codigo, nome))
                    banco().commit()
                    flash("Equipamento cadastrado.", "ok")
                    return redirect(url_for("equipamentos"))
                except Exception:
                    flash("Já existe um equipamento com esse código.", "erro")
        return render_template("equipamento_form.html")

    # ---------- empréstimos ----------
    @app.route("/emprestimos")
    @login_obrigatorio
    def emprestimos():
        return render_template("emprestimos.html", itens=listar_emprestimos())

    @app.route("/emprestimos/novo", methods=["GET", "POST"])
    @login_obrigatorio
    def emprestimo_novo():
        disponiveis = banco().execute(
            "SELECT * FROM equipamentos WHERE situacao = 'disponivel' "
            "ORDER BY nome").fetchall()
        if request.method == "POST":
            try:
                eq = banco().execute(
                    "SELECT * FROM equipamentos WHERE id = ?",
                    (request.form["equipamento_id"],)).fetchone()
                if eq is None:
                    raise RegraDeNegocioErro("Equipamento não encontrado.")
                pessoa = request.form["pessoa"].strip()
                if not pessoa:
                    raise RegraDeNegocioErro("Informe o nome da pessoa.")
                saida = date.fromisoformat(request.form["data_saida"])
                prazo = date.fromisoformat(request.form["prazo"])
                validar_disponibilidade(eq["situacao"])   # RN01
                validar_prazo(saida, prazo)               # RN02
                banco().execute(
                    "INSERT INTO emprestimos (equipamento_id, pessoa, "
                    "data_saida, prazo) VALUES (?, ?, ?, ?)",
                    (eq["id"], pessoa, saida.isoformat(), prazo.isoformat()))
                banco().execute(
                    "UPDATE equipamentos SET situacao = 'emprestado' "
                    "WHERE id = ?", (eq["id"],))
                banco().commit()
                flash("Empréstimo registrado.", "ok")
                return redirect(url_for("emprestimos"))
            except (RegraDeNegocioErro, ValueError) as erro:
                flash(str(erro) if isinstance(erro, RegraDeNegocioErro)
                      else "Datas inválidas.", "erro")
        return render_template("emprestimo_form.html",
                               disponiveis=disponiveis, hoje=hoje().isoformat())

    @app.route("/emprestimos/<int:eid>/devolver", methods=["POST"])
    @login_obrigatorio
    def devolver(eid):
        emp = banco().execute("SELECT * FROM emprestimos WHERE id = ?",
                              (eid,)).fetchone()
        if emp and emp["devolvido_em"] is None:
            banco().execute("UPDATE emprestimos SET devolvido_em = ? "
                            "WHERE id = ?", (hoje().isoformat(), eid))
            banco().execute("UPDATE equipamentos SET situacao = 'disponivel' "
                            "WHERE id = ?", (emp["equipamento_id"],))
            banco().commit()
            flash("Devolução registrada.", "ok")
        return redirect(url_for("emprestimos"))

    return app


if __name__ == "__main__":
    create_app().run(debug=True)
