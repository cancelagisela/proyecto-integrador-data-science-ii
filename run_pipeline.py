from src.ingesta_churn import cargar_churn
from src.procesamiento import procesar_churn
from src.database import guardar_churn, consultar_churn
from src.train import entrenar_modelo


def main():
    print("1. Cargando datos de Churn...")
    cargar_churn()

    print("2. Procesando con Polars y DuckDB...")
    procesar_churn()

    print("3. Guardando en SQLite...")
    guardar_churn()
    consultar_churn()

    print("4. Entrenando el modelo...")
    entrenar_modelo()

    print("Pipeline de Churn completado.")


if __name__ == "__main__":
    main()
