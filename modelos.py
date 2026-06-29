from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    rol = db.Column(db.String(20), nullable=False, default="cliente")
    boletos = db.relationship("Boleto", backref="usuario", lazy=True)

class Vuelo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    origen = db.Column(db.String(50), nullable=False)
    destino = db.Column(db.String(50), nullable=False)
    fecha = db.Column(db.String(20), nullable=False)
    precio = db.Column(db.Float, nullable=False)
    imagen = db.Column(db.String(200), nullable=True)
    slug = db.Column(db.String(100), unique=True)
    descripcion = db.Column(db.String(200), nullable=True)  
    boletos = db.relationship("Boleto", backref="vuelo", lazy=True)

class Boleto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuario.id"), nullable=False)
    vuelo_id = db.Column(db.Integer, db.ForeignKey("vuelo.id"), nullable=False)
    fecha_compra = db.Column(db.String(20), nullable=False)
    cantidad = db.Column(db.Integer, default=1)
