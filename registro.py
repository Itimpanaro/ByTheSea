from flask import Blueprint, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash
from modelos import db, Usuario

registro_bp = Blueprint("registro", __name__, url_prefix="/registro")

@registro_bp.route("/", methods=["GET", "POST"])
def registro():
    if request.method == "POST":
        nombre = request.form["nombre"]
        email = request.form["email"].lower()
        password = request.form["password"]

        errores = []
        if len(password) < 8:
            errores.append("La contraseña debe tener al menos 8 caracteres.")
        if not any(c.isupper() for c in password):
            errores.append("Debe contener al menos una letra mayúscula.")
        if not any(c.islower() for c in password):
            errores.append("Debe contener al menos una letra minúscula.")
        if not any(c.isdigit() for c in password):
            errores.append("Debe contener al menos un número.")
        if not any(c in "!@#$%^&*()-_=+[]{};:,.<>?/" for c in password):
            errores.append("Debe contener al menos un carácter especial.")

        if errores:
            return render_template("registro.html", errores=errores)

        nuevo_usuario = Usuario(
            nombre=nombre,
            email=email,
            password=generate_password_hash(password),
            rol="cliente"
        )

        db.session.add(nuevo_usuario)
        db.session.commit()

        session["usuario"] = nombre
        return redirect(url_for("index"))

    return render_template("registro.html")
