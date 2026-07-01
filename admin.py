from flask import Blueprint, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash
from modelos import Usuario, Vuelo, db

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/')
def admin():
    if session.get("rol") != "admin" or session.get("rol") is None:
        return redirect(url_for('index'))
    
    usuarios = Usuario.query.filter_by(rol="cliente").all()
    admins = Usuario.query.filter_by(rol="admin").all()
    vuelos = Vuelo.query.all()
    return render_template(
        "admin.html",
        usuarios=usuarios,
        vuelos=vuelos,
        admins=admins,
        error=request.args.get('error')
    )

@admin_bp.route('/nuevo', methods=['GET', 'POST'])
def nuevo_admin():
    if request.method == 'POST':
        nombre = request.form['nombre']
        email = request.form['email']
        password=generate_password_hash(request.form['password'])
        nuevo = Usuario(nombre=nombre, email=email, rol="admin", password=password)
        db.session.add(nuevo)
        db.session.commit()
        return redirect(url_for('admin.admin', tab='admins'))
    return render_template('nuevo_admin.html')

@admin_bp.route('/<int:id>/editar', methods=['GET', 'POST'])
def editar_admin(id):
    admin = Usuario.query.get_or_404(id)
    if request.method == 'POST':
        admin.nombre = request.form['nombre']
        admin.email = request.form['email']
        db.session.commit()
        return redirect(url_for('admin.admin', tab='admins'))
    return render_template('editar_admin.html', admin=admin)

@admin_bp.route('/<int:id>/eliminar', methods=['POST'])
def eliminar_admin(id):
    admin = Usuario.query.get_or_404(id)

    cantidad_admins = Usuario.query.filter_by(rol="admin").count()
    if cantidad_admins == 1:
        return redirect(url_for('admin.admin', error="No se puede eliminar el último admin" , tab='admins'))
    
    db.session.delete(admin)
    db.session.commit()
    return redirect(url_for('admin.admin', tab='admins'))

@admin_bp.route('/usuarios/nuevo', methods=['GET', 'POST'])
def nuevo_usuario():
    if request.method == 'POST':
        nombre = request.form['nombre']
        email = request.form['email']
        password = generate_password_hash(request.form['password'])
        nuevo = Usuario(nombre=nombre, email=email, rol="cliente", password=password)
        db.session.add(nuevo)
        db.session.commit()
        return redirect(url_for('admin.admin', tab='usuarios'))
    return render_template('nuevo_usuario.html')


@admin_bp.route('/usuarios/<int:id>/editar', methods=['GET', 'POST'])
def editar_usuario(id):
    usuario = Usuario.query.get_or_404(id)
    if request.method == 'POST':
        usuario.nombre = request.form['nombre']
        usuario.email = request.form['email']
        if request.form['password']:
            usuario.password = generate_password_hash(request.form['password'])
        db.session.commit()
        return redirect(url_for('admin.admin', tab='usuarios'))
    return render_template('editar_usuario.html', usuario=usuario)


@admin_bp.route('/usuarios/<int:id>/eliminar', methods=['POST'])
def eliminar_usuario(id):
    usuario = Usuario.query.get_or_404(id)
    db.session.delete(usuario)
    db.session.commit()
    return redirect(url_for('admin.admin', tab='usuarios'))