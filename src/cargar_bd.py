"""Paso L (bis) del ETL: cargar el resumen en una base de datos con ORM.

Usa SQLite: un motor que es solo un archivo .db, sin servidor que instalar.
El MISMO codigo sirve para PostgreSQL: basta cambiar la URL de conexion.
"""
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.modelo import Base, IngresoCategoria


def cargar_bd(resumen, ruta_db):
    # Asegura que la carpeta de la base exista.
    Path(ruta_db).parent.mkdir(parents=True, exist_ok=True)
    # 1. El motor: la conexion a la base. sqlite:/// = un archivo local.
    engine = create_engine(f"sqlite:///{ruta_db}")
    # 2. Crea la tabla a partir de la clase (solo si no existe).
    Base.metadata.create_all(engine)
    # 3. La sesion: la "conversacion" con la base.
    Session = sessionmaker(bind=engine)
    sesion = Session()
    # Borra lo anterior para no duplicar al re-ejecutar.
    sesion.query(IngresoCategoria).delete()
    # 4. Convierte cada fila del DataFrame en un objeto Python...
    for _, fila in resumen.iterrows():
        registro = IngresoCategoria(
            categoria=fila["categoria"],
            valor=int(fila["valor"]),
        )
        sesion.add(registro)   # ...y lo agrega a la sesion (aun no se guarda)
    sesion.commit()            # ahora si: escribe todo en la base de una vez
    print(f"[cargar_bd] {resumen.shape[0]} categorias guardadas en {ruta_db}")
    sesion.close()
