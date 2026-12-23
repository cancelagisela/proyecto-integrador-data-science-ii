import json
import os
from pathlib import Path

import requests


API_URL = os.getenv(
    "API_URL",
    "https://jsonplaceholder.typicode.com/users"
)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def ingestar_datos():
    """Extrae usuarios de la API y guarda los datos en JSON."""

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()

        usuarios = response.json()

        datos_limpios = []

        for usuario in usuarios:
            datos_limpios.append({
                "id": usuario["id"],
                "name": usuario["name"],
                "email": usuario["email"],
                "city": usuario["address"]["city"]
            })

        archivo_salida = DATA_DIR / "data_extracted.json"

        with open(archivo_salida, "w", encoding="utf-8") as archivo:
            json.dump(datos_limpios, archivo, indent=4, ensure_ascii=False)

        print(f"Datos guardados correctamente en: {archivo_salida}")

        return datos_limpios

    except requests.exceptions.RequestException as error:
        print(f"Error al consultar la API: {error}")
        raise

    except (KeyError, TypeError, ValueError) as error:
        print(f"Error al procesar los datos: {error}")
        raise


if __name__ == "__main__":
    ingestar_datos()
