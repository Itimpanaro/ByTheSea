from flask import Flask, render_template
from werkzeug.security import generate_password_hash
from productos import productos_bp
from carrito import carrito_bp
from index import index_bp
from destinos import destinos_bp
from login import login_bp
from logout import logout_bp
from registro import registro_bp
from admin import admin_bp
from modelos import db, Usuario, Vuelo, Boleto
from slug import generar_slug
import random

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///travel.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.secret_key = 'clavesuperhipermegasecretaysegura1234'

db.init_app(app)

app.register_blueprint(productos_bp)
app.register_blueprint(carrito_bp)
app.register_blueprint(index_bp)
app.register_blueprint(destinos_bp)
app.register_blueprint(login_bp)
app.register_blueprint(logout_bp)
app.register_blueprint(registro_bp)
app.register_blueprint(admin_bp)

with app.app_context():
    db.create_all()

    admin = Usuario.query.filter_by(email="admin@travel.com").first()
    if not admin:
        admin = Usuario(
            nombre="Admin",
            email="admin@travel.com",
            password=generate_password_hash("admin123"),
            rol="admin"
        )
        db.session.add(admin)
        db.session.commit()

    if Vuelo.query.count() == 0:
        destinos_mock = [
            {"origen": "Buenos Aires", "destino": "Bariloche", "fecha": "2026-07-01", "precio": 450,
             "imagen": "img/bariloche.jpg", "descripcion": "Montañas y lagos patagónicos"},
            {"origen": "Buenos Aires", "destino": "Iguazú", "fecha": "2026-07-05", "precio": 380,
             "imagen": "img/iguazu.jpg", "descripcion": "Las cataratas más impresionantes"},
            {"origen": "Buenos Aires", "destino": "Salta", "fecha": "2026-07-10", "precio": 320,
             "imagen": "img/salta.jpg", "descripcion": "Paisajes del norte argentino"},
            {"origen": "Buenos Aires", "destino": "Mendoza", "fecha": "2026-07-15", "precio": 400,
             "imagen": "img/mendoza.jpg", "descripcion": "Viñedos y cordillera"},
            {"origen": "Buenos Aires", "destino": "Ushuaia", "fecha": "2026-07-20", "precio": 500,
             "imagen": "img/ushuaia.jpg", "descripcion": "Fin del mundo y glaciares"},
        ]

        for d in destinos_mock:
            vuelo = Vuelo(
                origen=d["origen"],
                destino=d["destino"],
                fecha=d["fecha"],
                precio=d["precio"],
                slug=generar_slug(d["destino"]),
                descripcion=d["descripcion"],
                imagen=d["imagen"]
            )
            db.session.add(vuelo)
        db.session.commit()

@app.route('/')
def index():
    vuelos = Vuelo.query.all()
    destinos = random.sample(vuelos, min(3, len(vuelos)))
    return render_template("index.html", destinos=destinos)

if __name__ == '__main__':
    app.run(debug=True)
