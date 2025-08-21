from db.base import Base

# Importação de bibliotecas para tipos de dados especificos
from sqlalchemy import Column, String, Integer, Boolean


class Usuario(Base):
    # Parametro para nomear a tabela no bd
    __tablename__ = "usuarios"
    # Criação de colunas na tabela usuario;
    # Sintaxe de criação > nome_obj = Coluna("nome_obj", TipoDado)
    id = Column("id", Integer)
    nome = Column("nome", String)
    email = Column("email", String)
    senha = Column("senha", String)
    usr_ativo = Column("usr_ativo", Boolean)

    # Função __init__ recebe como parametro as colunas contidas na classe
    # A coluna id não precisa ser declarada pois eh criada automaticamente ao inicializar a classe
    def __init__(self, nome, email, senha, usr_ativo=True):

        self.nome = nome
        self.email = email
        self.senha = senha
        self.usr_ativo = usr_ativo
