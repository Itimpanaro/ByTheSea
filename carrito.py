from flask import Blueprint, render_template, session, redirect, url_for, request
from modelos import Vuelo

carrito_bp = Blueprint('carrito', __name__, url_prefix='/carrito')

@carrito_bp.route('/')
def verCarrito():
    carrito = session.get("carrito", [])
    vuelos = Vuelo.query.filter(Vuelo.id.in_(carrito)).all() if carrito else []
    return render_template("carrito.html", vuelos=vuelos)

@carrito_bp.route('/agregar/<int:vuelo_id>')
def agregar(vuelo_id):
    carrito = session.get("carrito", [])
    carrito.append(vuelo_id)
    session["carrito"] = carrito

    next_url = request.args.get("next")
    if next_url:
        return redirect(next_url)
    return redirect(url_for("productos.listaProductos"))

@carrito_bp.route('/vaciar')
def vaciar():
    session.pop("carrito", None)
    return redirect(url_for("carrito.verCarrito"))

@carrito_bp.route('/eliminar/<int:vuelo_id>')
def eliminar(vuelo_id):
    carrito = session.get("carrito", [])
    if vuelo_id in carrito:
        carrito.remove(vuelo_id)
        session["carrito"] = carrito
    return redirect(url_for("carrito.verCarrito"))
