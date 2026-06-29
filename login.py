from flask import session, redirect, url_for, request, Blueprint, render_template
from werkzeug.security import check_password_hash
from modelos import Usuario

login_bp = Blueprint('login', __name__, url_prefix='/login')

@login_bp.route('/', methods=['GET', 'POST'])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        usuario = Usuario.query.filter_by(email=email).first()

        if usuario and check_password_hash(usuario.password, password):
            session["usuario"] = usuario.nombre
            session["rol"] = usuario.rol
            return redirect(url_for("index"))
        else:
            return render_template("login.html", error="Credenciales incorrectas", form=request.form)

    return render_template("login.html")
