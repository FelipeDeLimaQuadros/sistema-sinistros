from flask import Blueprint, render_template, request, redirect, session, url_for
from werkzeug.security import check_password_hash
from app.models import obter_usuario

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/login', methods=["GET", "POST"])
def login():
    if request.method == 'POST':
        usuario = request.form["usuario"]
        senha = request.form["senha"]

        user = obter_usuario(usuario)

        if user and check_password_hash(user['senha'], senha):
            session['usuario_id'] = user['id']
            session['usuario'] = user['usuario']
            return redirect(url_for('sinistros.home'))
        else:
            return render_template('login.html', erro="Usuário ou senha incorretos")
    
    return render_template('login.html')


@auth_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('auth.login'))
