from pathlib import Path

import duckdb
import polars as pl


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def procesar_datos():
    """Procesa los datos de usuarios utilizando Polars y DuckDB."""

    archivo_entrada = DATA_DIR / "data_extracted.json"

    if not archivo_entrada.exists():
        raise FileNotFoundError(
            "No se encontraron los datos. Ejecuta primero ingesta.py"
        )

    # 1. Leer los datos con Polars
    df = pl.read_json(archivo_entrada)

    # 2. Limpiar los registros
    df = (
        df.unique(subset=["id"])
        .drop_nulls(subset=["id", "name", "email", "city"])
        .with_columns([
            pl.col("name").str.strip_chars(),
            pl.col("email").str.to_lowercase(),
            pl.col("city").str.strip_chars()
        ])
    )

    # 3. Analizar los datos con DuckDB
    con = duckdb.connect(database=":memory:")

    try:
        con.register("usuarios", df.to_arrow())

        resultado = con.execute("""
            SELECT
                city,
                COUNT(*) AS total_usuarios
            FROM usuarios
            GROUP BY city
            ORDER BY total_usuarios DESC
        """).fetchdf()

    finally:
        con.close()

    # 4. Guardar los datos procesados
    archivo_salida = DATA_DIR / "usuarios_procesados.parquet"
    df.write_parquet(archivo_salida)

    print("Procesamiento completado correctamente.")
    print(resultado)

    return df


if __name__ == "__main__":
    procesar_datos()
