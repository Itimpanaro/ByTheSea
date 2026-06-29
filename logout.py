from flask import Blueprint, render_template, request, redirect, url_for, session

logout_bp = Blueprint('logout', __name__, url_prefix='/logout')
    
@logout_bp.route('/')
def logout():
    session.clear()
    return redirect(url_for('index'))
