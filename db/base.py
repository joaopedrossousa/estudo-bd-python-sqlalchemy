from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from models.livros import Livro

db = create_engine("sqlite:///banco_de_dados" ".db")

# Parametro que aponta para o banco de dados
Session = sessionmaker(bind=db)

# Carregue o objeto da sessão em uma variavel
session = Session()

Base = declarative_base()
Base.metadata.create_all(bind=db)
