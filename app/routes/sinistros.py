from flask import Blueprint, render_template, request, redirect, session, url_for
from app.utils import login_requerido
from app.models import obter_sinistros, inserir_sinistro

sinistros_bp = Blueprint('sinistros', __name__)


@sinistros_bp.route('/')
@login_requerido
def home():
    sinistros = obter_sinistros()
    return render_template(
        'index.html',
        sinistros=sinistros,
        usuario=session.get('usuario')
    )


@sinistros_bp.route('/novo_sinistro', methods=["GET", "POST"])
@login_requerido
def novo():
    if request.method == 'POST':
        try:
            inserir_sinistro(
                tecnico=request.form["tecnico"],
                data_ocorrencia=request.form["data_ocorrencia"],
                data_aviso=request.form["data_aviso"],
                numero_sinistro=request.form["numero_sinistro"],
                seguradora=request.form["seguradora"],
                placa_segurado=request.form["placa_segurado"],
                placa_terceiro=request.form["placa_terceiro"],
                status=request.form["status"],
                prejuizo=request.form["prejuizo"],
                observacao=request.form["observacao"],
            )
            return redirect(url_for('sinistros.home'))
        
        except Exception as e:
            return render_template("novo_sinistro.html",
                                   usuario=session.get('usuario'),
                                   erro="Erro, tente novamente!!")
    
    return render_template("novo_sinistro.html", usuario=session.get('usuario'))
