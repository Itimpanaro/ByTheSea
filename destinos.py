import os
from flask import request, redirect, url_for, render_template, Blueprint
from werkzeug.utils import secure_filename
from slug import generar_slug
from modelos import Vuelo, db

destinos_bp = Blueprint('destinos', __name__)
UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static', 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@destinos_bp.route('/destino/<slug>')
def destino(slug):
    vuelo = Vuelo.query.filter_by(slug=slug).first_or_404()
    return render_template("destino.html", destino=vuelo)

@destinos_bp.route('/destinos/<int:id>/editar', methods=['GET', 'POST'])
def editar_destino(id):
    vuelo = Vuelo.query.get_or_404(id)
    if request.method == 'POST':
        vuelo.destino = request.form['destino']
        vuelo.origen = request.form['origen']
        vuelo.fecha = request.form['fecha']
        vuelo.precio = request.form['precio']
        vuelo.descripcion = request.form['descripcion']
        vuelo.slug = generar_slug(request.form['destino'])

        imagen_file = request.files.get('imagen')
        if imagen_file and imagen_file.filename != '':
            filename = secure_filename(imagen_file.filename)
            path = os.path.join(UPLOAD_FOLDER, filename)

            if vuelo.imagen:
                old_path = os.path.join(UPLOAD_FOLDER, os.path.basename(vuelo.imagen))
                if os.path.exists(old_path):
                    os.remove(old_path)

            imagen_file.save(path)
            vuelo.imagen = f"uploads/{filename}"

        db.session.commit()
        return redirect(url_for('admin.admin', tab='destinos'))
    return render_template('editar_destino.html', vuelo=vuelo)

@destinos_bp.route('/destinos/<int:id>/eliminar', methods=['POST'])
def eliminar_destino(id):
    vuelo = Vuelo.query.get_or_404(id)

    if vuelo.imagen:
        old_path = os.path.join(UPLOAD_FOLDER, os.path.basename(vuelo.imagen))
        if os.path.exists(old_path):
            os.remove(old_path)

    db.session.delete(vuelo)
    db.session.commit()
    return redirect(url_for('admin.admin', tab='destinos'))

@destinos_bp.route('/destinos/nuevo', methods=['GET', 'POST'])
def nuevo_destino():
    if request.method == 'POST':
        if not all([request.form.get('destino'),
                    request.form.get('origen'),
                    request.form.get('fecha'),
                    request.form.get('precio'),
                    request.form.get('descripcion')]):
            return render_template('nuevo_destino.html', error="La imagen es obligatoria", form=request.form)

        imagen_file = request.files.get('imagen')
        if not imagen_file or imagen_file.filename == '':
            return render_template('nuevo_destino.html', error="La imagen es obligatoria", form=request.form)

        filename = secure_filename(imagen_file.filename)
        path = os.path.join(UPLOAD_FOLDER, filename)
        imagen_file.save(path)

        nuevo = Vuelo(
            destino=request.form['destino'],
            origen=request.form['origen'],
            fecha=request.form['fecha'],
            precio=request.form['precio'],
            descripcion=request.form['descripcion'],
            slug=generar_slug(request.form['destino']),
            imagen=f"uploads/{filename}"
        )
        db.session.add(nuevo)
        db.session.commit()
        return redirect(url_for('admin.admin', tab='destinos'))
    return render_template('nuevo_destino.html')
