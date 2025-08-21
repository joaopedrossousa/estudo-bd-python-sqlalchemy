from db.base import Base, engine

import models.usuarios
import models.livros

# Cria as tabelas conhecidas pelo metadata
Base.metadata.create_all(bind=engine)

import seed

seed.criar_usuario()
