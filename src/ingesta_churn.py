from pathlib import Path

import polars as pl


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

CSV_PATH = DATA_DIR / "WA_Fn-UseC_-Telco-Customer-Churn.csv"


def cargar_churn():
    """Carga el dataset Telco Customer Churn."""

    if not CSV_PATH.exists():
        raise FileNotFoundError(
            f"No se encontró el archivo: {CSV_PATH}"
        )

    df = pl.read_csv(
        CSV_PATH,
        infer_schema_length=10000
    )

    print(f"Dataset cargado: {df.height} filas")
    print(f"Columnas: {df.width}")

    return df


if __name__ == "__main__":
    cargar_churn()
