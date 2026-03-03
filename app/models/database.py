import sqlite3
import os


def conectar_banco():
    # o banco fica na raiz do projeto, ao lado de main.py e criar_banco.py
    base = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    caminho = os.path.join(base, "banco.db")
    
    con = sqlite3.connect(caminho)
    # transforma cada coluna em dicionário (acesso por nome)
    con.row_factory = sqlite3.Row
    return con


def obter_usuario(usuario):
    con = conectar_banco()
    user = con.execute(
        "SELECT id, usuario, senha FROM usuarios WHERE usuario = ?",
        (usuario,)
        ).fetchone()
    con.close()
    
    return user


def obter_sinistros():
    con = conectar_banco()
    sinistros = con.execute("SELECT * FROM sinistros").fetchall()
    con.close()
    
    return sinistros


def inserir_sinistro(
        tecnico: str, data_ocorrencia: str, data_aviso: str,
        numero_sinistro: str, seguradora: str, placa_segurado: str,
        placa_terceiro: str, status: str, prejuizo: float,
        observacao: str):
    

    con = conectar_banco()
    con.execute(
        """
        INSERT INTO sinistros 
        (tecnico, data_ocorrencia, data_aviso, numero_sinistro, seguradora, 
         placa_segurado, placa_terceiro, status, prejuizo, observacao)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (tecnico, data_ocorrencia, data_aviso, numero_sinistro, seguradora,
         placa_segurado, placa_terceiro, status, prejuizo, observacao)
    )
    con.commit()
    con.close()
