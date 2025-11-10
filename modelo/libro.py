from pathlib import Path
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

# --- Configuración base de datos ---
Base = declarative_base()

DATA_DIR = Path("datos")
DATA_DIR.mkdir(exist_ok=True)
DB_PATH = DATA_DIR / "libros.db"
DB_URL = f"sqlite:///{DB_PATH.as_posix()}"

# --- Motor de conexión ---
engine = create_engine(DB_URL, echo=True, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)

# --- Modelo ORM ---
class Libro(Base):
    __tablename__ = "libros"

    id = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String, nullable=False)
    autor = Column(String, nullable=False)
    precio = Column(Float, nullable=False)

    def __repr__(self):
        return f"<Libro id={self.id} titulo='{self.titulo}' autor='{self.autor}' precio={self.precio:.2f}>"

# Crear las tablas en la base de datos
Base.metadata.create_all(engine)
