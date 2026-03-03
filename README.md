- Sistema de cadastro de sinistros veiculares.

Projeto desenvolvido para estudar e praticar desenvolvimento web com Python.

Sistema web para cadastro e listagem de sinistros veiculares com autenticação de usuário.

Tecnologias:
- Python
- Flask
- SQLite
- Bootstrap 5


sistema_sinistro/
├── app/
│   ├── models/        # CONSULTA BANCO DE DADOS
│   ├── routes/        # ROTAS
│   ├── utils/         # FUNÇÃO DECORADA DE LOGIN REQUERIDO
│   ├── templates/     # HTML
│   ├── static/        # CSS
│   └── __init__.py    # FLASK COM BLUEPRINTS
├── criar_banco.py     # CRIA O BANCO DE DADOS E O USUÁRIO ADMIN
├── main.py            # INICIA A APLICAÇÃO
└── requirements.txt

python criar_banco.py

python main.py

Login padrão: usuário "admin" / senha "admin123"


- Login e logout com senha com hash;
- Cadastro de sinistros;
- Listagem de sinistros em tabela;


- Neste projeto aprendi a criar rotas com Flask usando Blueprints, conectar e manipular um banco de dados SQLite com Python, renderizar páginas dinâmicas com Jinja2, implementar autenticação de usuários com sessão e organizar o projeto separando as responsabilidades em módulos.

