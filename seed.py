from db.base import SessionLocal
from models.usuarios import Usuario
from models.livros import Livro


def criar_usuario():
    nome = input("Informe o nome: ")
    email = input("Informe o email: ")
    senha = input("Informe a senha: ")

    with SessionLocal() as session:
        novo_usuario = Usuario(nome=nome, email=email, senha=senha)
        session.add(novo_usuario)
        session.commit()
