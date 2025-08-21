from db.base import Base
from sqlalchemy import Column, String, Integer, ForeignKey


class Livro(Base):
    __tablename__ = "livros"
    # Criação de colunas na tabela Livros;
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    titulo = Column(String, nullable=True)
    qtde_paginas = Column(Integer, nullable=True)
    autor = Column(String, nullable=True)
    # Registrar uma coluna para um usuario
    # No exemplo, um usuario pode ter varios livros
    # Importe a bibli ForeingKey
    dono_livro = Column(Integer, ForeignKey("usuarios.id"), nullable=True)

    def __init__(self, titulo, qtde_paginas, autor, dono_livro):
        self.titulo = titulo
        self.qtde_paginas = qtde_paginas
        self.autor = autor
        self.dono_livro = dono_livro
