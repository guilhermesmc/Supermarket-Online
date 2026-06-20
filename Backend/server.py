import os, sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from flask import Flask, request, redirect, render_template
from CRUD.services import insert, read

app = Flask(__name__)

@app.route("/cadastro", methods=["GET", "POST"])
def cadastra_usuario():

    if request.method == 'POST':
        nome = request.form.get('nome')
        email = request.form.get('email')
        password = request.form.get('password')

        values = {
            "nome":nome,
            "email":email,
            "password":password
        }

        insert("usuarios", values)

        return redirect('/')
    else:
        return render_template('index.html')

@app.route("/")
def check_health():
    return ("Sucesso!")


if __name__ == "__main__":
    app.run(debug=True)