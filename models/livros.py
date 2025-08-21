from db.base import Base
from sqlalchemy import Column, String, Integer, ForeignKey


class Livro(Base):
    __tablename__ = "livros"
    # Criação de colunas na tabela Livros;
    id = Column("id", Integer)
    titulo = Column("titulo", String)
    qtde_paginas = Column("qtde_paginas", Integer)
    autor = Column("autor", String)
    # Registrar uma coluna para um usuario
    # No exemplo, um usuario pode ter varios livros
    # Importe a bibli ForeingKey
    dono_livro = Column("dono_livro", ForeignKey("usuarios.id"))

    def __init__(self, titulo, qtde_paginas, autor, dono_livro):
        self.titulo = titulo
        self.qtde_paginas = qtde_paginas
        self.autor = autor
        self.dono_livro = dono_livro
