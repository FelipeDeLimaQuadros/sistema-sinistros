#Importar módulos de banco de dados

from app.models.database import conectar_banco, obter_usuario, obter_sinistros, inserir_sinistro

__all__ = [
    'conectar_banco',
    'obter_usuario',
    'obter_sinistros',
    'inserir_sinistro'
]
#all = Python usa para definir o que é exportado do módulo.