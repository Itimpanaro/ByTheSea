from flask import Blueprint, render_template
from modelos import Vuelo
from random import random

index_bp = Blueprint('index', __name__, url_prefix='/index')

@index_bp.route('/')
def index():
    vuelos = Vuelo.query.all()
    destinos = random.sample(vuelos, min(3, len(vuelos)))
    return render_template("index.html", destinos=destinos)