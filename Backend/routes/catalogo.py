from flask import Blueprint , request, redirect, render_template
from werkzeug.utils import secure_filename
from CRUD.services import insert, read
import os

catalogo_bp = Blueprint('catalogo', __name__, template_folder='templates')

@catalogo_bp.route('/add-product', methods=['GET', 'POST'])
def create_product():
    if request.method == 'POST':
        name = request.form['nome']
        price = request.form['preco']
        stock = request.form['estoque']
        imagem = request.files['imagem']

        nome_arquivo = secure_filename(imagem.filename)

        path = os.path.join(
            "static",
            "uploads",
            nome_arquivo
        )

        imagem.save(path)

        values = {
            "nome": name,
            "preco": price,
            "estoque": stock
        }

        insert("produtos", values)
        return redirect("/catalogo/add-product")

    else:
        return render_template('add-product.html')

@catalogo_bp.route('/', methods=['GET', 'POST'])
def list_products():
    if request.method == 'GET':
        produtos = read("*", "produtos", 1, 1)[1]

        return render_template('catalogo.html', produtos=produtos)
    
    else:
        return render_template('catalogo.html')

    
    


    

