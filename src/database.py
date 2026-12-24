from pathlib import Path

import polars as pl
from sqlalchemy import create_engine, text


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

PARQUET_PATH = DATA_DIR / "churn_procesado.parquet"
DB_PATH = DATA_DIR / "churn.db"


def guardar_churn():
    """Guarda el dataset procesado en SQLite usando SQLAlchemy."""

    if not PARQUET_PATH.exists():
        raise FileNotFoundError(
            "No se encontró churn_procesado.parquet. "
            "Ejecuta primero procesamiento.py"
        )

    df = pl.read_parquet(PARQUET_PATH)

    engine = create_engine(f"sqlite:///{DB_PATH}")

    # Convertimos a Pandas para guardar mediante SQLAlchemy
    df_pandas = df.to_pandas()

    df_pandas.to_sql(
        "clientes_churn",
        con=engine,
        if_exists="replace",
        index=False
    )

    print("Datos de Churn guardados correctamente en SQLite.")

    return engine


def consultar_churn():
    """Consulta la cantidad de clientes almacenados."""

    engine = create_engine(f"sqlite:///{DB_PATH}")

    with engine.connect() as conexion:
        resultado = conexion.execute(
            text("SELECT COUNT(*) FROM clientes_churn")
        )

        total = resultado.scalar()

    print(f"Total de clientes en la base de datos: {total}")

    return total


if __name__ == "__main__":
    guardar_churn()
    consultar_churn()
