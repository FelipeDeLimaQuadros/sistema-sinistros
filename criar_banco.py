import sqlite3
import os
from werkzeug.security import generate_password_hash

base = os.path.dirname(os.path.abspath(__file__))
caminho_db = os.path.join(base, "banco.db")

con = sqlite3.connect(caminho_db)
cursor = con.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario TEXT UNIQUE NOT NULL,
    senha TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS sinistros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tecnico TEXT NOT NULL,
    data_ocorrencia TEXT NOT NULL,
    data_aviso TEXT NOT NULL,
    numero_sinistro TEXT UNIQUE NOT NULL,
    seguradora TEXT NOT NULL,
    placa_segurado TEXT NOT NULL,
    placa_terceiro TEXT,
    status TEXT,
    prejuizo FLOAT,
    observacao TEXT
)""")


try:
    senha_hash = generate_password_hash("admin123")
    cursor.execute(
        "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
        ("admin", senha_hash)
    )
    
except sqlite3.IntegrityError:
    print("Usuário já existente.")


try:
    cursor.execute(
        """
        INSERT INTO sinistros 
        (tecnico, data_ocorrencia, data_aviso, numero_sinistro, seguradora, 
         placa_segurado, placa_terceiro, status, prejuizo, observacao)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        ('Felipe', '2024-06-01', '2024-06-02', '123456789', 'Seguradora XYZ',
         'ABC1234', 'DEF5678', 'Em andamento', '5000.00', 'Sinistro em análise')
    )
except sqlite3.IntegrityError:
    print("Já existe um sinistro exemplo.")


con.commit()
con.close()

