from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)
app.secret_key = "chave-local-do-projeto"

# Configure a senha abaixo conforme seu MySQL.
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",  # Ex.: "123456" se essa for sua senha do MySQL
    "database": "cadastro_alunos"
}

def conectar():
    return mysql.connector.connect(**DB_CONFIG)

@app.route("/")
def inicio():
    alunos = []
    try:
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)
        cursor.execute("SELECT * FROM alunos ORDER BY nome")
        alunos = cursor.fetchall()
        cursor.close()
        conexao.close()
    except Error as erro:
        flash(f"Erro ao conectar ao MySQL: {erro}", "erro")
    return render_template("index.html", alunos=alunos)

@app.route("/cadastrar", methods=["POST"])
def cadastrar():
    nome = request.form.get("nome", "").strip()
    idade = request.form.get("idade", "").strip()
    turma = request.form.get("turma", "").strip()
    email = request.form.get("email", "").strip()

    if not nome or not idade or not turma:
        flash("Preencha nome, idade e turma.", "erro")
        return redirect(url_for("inicio"))

    try:
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(
            "INSERT INTO alunos (nome, idade, turma, email) VALUES (%s, %s, %s, %s)",
            (nome, int(idade), turma, email or None)
        )
        conexao.commit()
        cursor.close()
        conexao.close()
        flash("Aluno cadastrado com sucesso!", "sucesso")
    except (Error, ValueError) as erro:
        flash(f"Não foi possível cadastrar: {erro}", "erro")
    return redirect(url_for("inicio"))

@app.route("/editar/<int:aluno_id>", methods=["POST"])
def editar(aluno_id):
    nome = request.form.get("nome", "").strip()
    idade = request.form.get("idade", "").strip()
    turma = request.form.get("turma", "").strip()
    email = request.form.get("email", "").strip()

    try:
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(
            """UPDATE alunos
               SET nome=%s, idade=%s, turma=%s, email=%s
               WHERE id=%s""",
            (nome, int(idade), turma, email or None, aluno_id)
        )
        conexao.commit()
        cursor.close()
        conexao.close()
        flash("Dados do aluno atualizados!", "sucesso")
    except (Error, ValueError) as erro:
        flash(f"Não foi possível editar: {erro}", "erro")
    return redirect(url_for("inicio"))

@app.route("/excluir/<int:aluno_id>", methods=["POST"])
def excluir(aluno_id):
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute("DELETE FROM alunos WHERE id=%s", (aluno_id,))
        conexao.commit()
        cursor.close()
        conexao.close()
        flash("Aluno excluído!", "sucesso")
    except Error as erro:
        flash(f"Não foi possível excluir: {erro}", "erro")
    return redirect(url_for("inicio"))

if __name__ == "__main__":
    app.run(debug=True)
