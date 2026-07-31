import os, sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from flask import Flask
from routes.auth import auth_bp
from routes.catalogo import catalogo_bp

app = Flask(__name__)

app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(catalogo_bp, url_prefix='/catalogo')

@app.route("/")
def home_page():
    return ("<h1>Bem Vindo a home page do E-commerce!</h1>")

if __name__ == "__main__":
    app.run(debug=True)