from flask import Blueprint, render_template
from modelos import Vuelo

productos_bp = Blueprint('productos', __name__, url_prefix='/productos')

@productos_bp.route('/')
def listaProductos():
    vuelos = Vuelo.query.all()
    return render_template("productos.html", vuelos=vuelos)
