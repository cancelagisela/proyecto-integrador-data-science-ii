from pathlib import Path

import duckdb
import polars as pl


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

CSV_PATH = DATA_DIR / "WA_Fn-UseC_-Telco-Customer-Churn.csv"
PARQUET_PATH = DATA_DIR / "churn_procesado.parquet"


def procesar_churn():
    """Limpia y transforma los datos Telco Customer Churn."""

    if not CSV_PATH.exists():
        raise FileNotFoundError(
            f"No se encontró el dataset: {CSV_PATH}"
        )

    # 1. Leer el CSV con Polars
    df = pl.read_csv(
        CSV_PATH,
        infer_schema_length=10000
    )

    # 2. Limpiar los datos
    df = (
        df.unique(subset=["customerID"])
        .with_columns([
            pl.col("TotalCharges")
            .cast(pl.Float64, strict=False),

            pl.col("MonthlyCharges")
            .cast(pl.Float64, strict=False),

            pl.col("tenure")
            .cast(pl.Int64, strict=False)
        ])
        .drop_nulls(subset=["TotalCharges", "MonthlyCharges", "tenure", "Churn"])
    )

    # 3. Analizar con DuckDB
    con = duckdb.connect(database=":memory:")

    try:
        con.register("clientes", df.to_arrow())

        resultado = con.execute("""
            SELECT
                Churn,
                COUNT(*) AS total_clientes,
                ROUND(AVG(MonthlyCharges), 2) AS cargo_mensual_promedio
            FROM clientes
            GROUP BY Churn
            ORDER BY Churn
        """).fetchdf()

        print("Resumen de clientes por Churn:")
        print(resultado)

    finally:
        con.close()

    # 4. Guardar los datos procesados
    df.write_parquet(PARQUET_PATH)

    print(f"Datos procesados guardados en: {PARQUET_PATH}")

    return df


if __name__ == "__main__":
    procesar_churn()
