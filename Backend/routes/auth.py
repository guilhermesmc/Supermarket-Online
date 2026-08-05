from flask import Blueprint, request, redirect, render_template
from CRUD.services import insert, read
import bcrypt

auth_bp = Blueprint('auth', __name__, template_folder='templates')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        nome = request.form['nome']
        email = request.form['email']
        password = request.form['password']
        password_confirm = request.form['password2']

        if password != password_confirm:
            print("As senhas não são iguais!")
            return redirect("/auth/register")

        salt = bcrypt.gensalt()
        hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

        values = {
            "nome":nome,
            "email":email,
            "password":hashed_password
        }

        query = insert("usuarios", values)
    
        if not query:
            print("Registro criado com sucesso, redirecionando para tela de login!")
            return redirect("/auth/login")
        else:
            return redirect("/auth/register")
    else:
        return render_template('register.html')

@auth_bp.route("/login", methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        values = {
            "email": email,
            "password": password
       }

        query = read("password", "usuarios", "email", values['email'])
        
        if query:
            hash_stored = query[0][0].encode('utf-8')
            
            if bcrypt.checkpw(values['password'].encode('utf-8'), hash_stored):
                print("Usuario autenticado com sucesso! redirecionando para a home page.")
                return redirect("/")
            else:
                print("Senha incorreta!")
                return redirect("/auth/login")
        else:
            print("Usuario nao encontrado!")
            return redirect("/auth/login")

    else:
        return render_template('login.html')