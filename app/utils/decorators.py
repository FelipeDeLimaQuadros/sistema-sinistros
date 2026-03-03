
from functools import wraps
from flask import session, redirect, url_for


def login_requerido(f):
    @wraps(f)
    def verificacao(*args, **kwargs):
        if 'usuario_id' not in session:
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return verificacao
