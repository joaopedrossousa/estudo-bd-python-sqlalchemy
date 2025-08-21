from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


DATABASE_URL = "sqlite:///banco_de_dados.db"

engine = create_engine(DATABASE_URL, echo=True)  # echo=True opcional p/ log SQL

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

Base = declarative_base()
