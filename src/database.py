from pathlib import Path

import polars as pl
from sqlalchemy import (
    create_engine,
    MetaData,
    Table,
    Column,
    Integer,
    String,
    insert,
    select
)


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "usuarios.db"


metadata = MetaData()

usuarios = Table(
    "usuarios",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String, nullable=False),
    Column("email", String, nullable=False),
    Column("city", String, nullable=False)
)


def guardar_datos():
    """Guarda los usuarios procesados en SQLite usando SQLAlchemy."""

    archivo_entrada = DATA_DIR / "usuarios_procesados.parquet"

    if not archivo_entrada.exists():
        raise FileNotFoundError(
            "No se encontraron datos procesados. "
            "Ejecuta primero procesamiento.py"
        )

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    df = pl.read_parquet(archivo_entrada)

    engine = create_engine(f"sqlite:///{DB_PATH}")

    metadata.create_all(engine)

    with engine.begin() as conexion:
        conexion.execute(usuarios.delete())

        conexion.execute(
            insert(usuarios),
            df.to_dicts()
        )

    print("Datos guardados correctamente en SQLite.")

    return engine


def consultar_datos():
    """Consulta los usuarios almacenados en la base de datos."""

    engine = create_engine(f"sqlite:///{DB_PATH}")

    with engine.connect() as conexion:
        resultado = conexion.execute(select(usuarios))
        registros = resultado.fetchall()

    return registros


if __name__ == "__main__":
    guardar_datos()
    print(consultar_datos())
