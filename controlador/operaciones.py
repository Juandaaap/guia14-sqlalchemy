from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import select, update, delete
from modelo.libro import Libro, SessionLocal


def agregar(titulo: str, autor: str, precio: float) -> None:
    session = SessionLocal()
    try:
        nuevo = Libro(titulo=titulo, autor=autor, precio=precio)
        session.add(nuevo)
        session.commit()
        print(f"Agregado: {nuevo}")
    except SQLAlchemyError as e:
        session.rollback()
        print("Error al agregar. Transacción revertida.")
        print("Detalle:", e)
    finally:
        session.close()


def listar():
    session = SessionLocal()
    try:
        stmt = select(Libro).order_by(Libro.id.asc())
        return session.execute(stmt).scalars().all()
    finally:
        session.close()


def buscar_por_autor(autor: str):
    session = SessionLocal()
    try:
        stmt = select(Libro).where(Libro.autor == autor).order_by(Libro.titulo.asc())
        return session.execute(stmt).scalars().all()
    finally:
        session.close()


def actualizar_precio(titulo: str, nuevo_precio: float) -> bool:
    session = SessionLocal()
    try:
        stmt = update(Libro).where(Libro.titulo == titulo).values(precio=nuevo_precio)
        result = session.execute(stmt)
        session.commit()
        return result.rowcount > 0
    except SQLAlchemyError as e:
        session.rollback()
        print("Error en actualización. Transacción revertida.")
        print("Detalle:", e)
        return False
    finally:
        session.close()


def eliminar_por_titulo(titulo: str) -> int:
    session = SessionLocal()
    try:
        stmt = delete(Libro).where(Libro.titulo == titulo)
        result = session.execute(stmt)
        session.commit()
        return result.rowcount or 0
    except SQLAlchemyError as e:
        session.rollback()
        print("Error en eliminación. Transacción revertida.")
        print("Detalle:", e)
        return 0
    finally:
        session.close()
