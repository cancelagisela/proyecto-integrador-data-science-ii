
# Proyecto Integrador Data Science II

## Predicción de abandono de clientes (Telco Customer Churn)

Proyecto integrador de Data Science II desarrollado en Python y ejecutado y validado en Google Colab. Su objetivo es construir un pipeline reproducible para analizar datos de clientes de telecomunicaciones y entrenar un modelo de clasificación que permita identificar posibles abandonos del servicio (Churn).

## Objetivo

Aplicar técnicas de procesamiento, persistencia y Machine Learning para predecir el abandono de clientes, utilizando datos históricos del conjunto Telco Customer Churn.

El proyecto integra:

- Python
- Polars
- DuckDB
- SQLite
- SQLAlchemy 2.0
- Scikit-Learn
- GridSearchCV

## Estructura del proyecto

```text
proyecto-integrador-data-science-ii/
├── data/
│   └── WA_Fn-UseC_-Telco-Customer-Churn.csv
├── src/
│   ├── ingesta.py
│   ├── ingesta_churn.py
│   ├── procesamiento.py
│   ├── database.py
│   └── train.py
├── .env.example
├── .gitignore
├── requirements.txt
├── run_pipeline.py
└── README.md
```

Las carpetas `models/` y `results/` se generan durante el entrenamiento. La base de datos SQLite y el archivo Parquet también se generan al ejecutar el pipeline.

## Flujo principal de datos

1. **Carga:** `ingesta_churn.py` lee el dataset CSV de Telco Customer Churn.
2. **Procesamiento:** `procesamiento.py` limpia los registros con Polars y realiza consultas analíticas con DuckDB.
3. **Persistencia:** `database.py` guarda los datos procesados en SQLite utilizando SQLAlchemy.
4. **Machine Learning:** `train.py` lee la tabla `clientes_churn` desde SQLite, prepara las variables, optimiza una regresión logística con GridSearchCV y evalúa el modelo.
5. **Resultados:** se guardan el modelo entrenado y las métricas de evaluación.

El archivo `run_pipeline.py` coordina estas etapas.

## Instalación

Se recomienda utilizar un entorno virtual con una versión de Python compatible con las dependencias.

```bash
python -m venv .venv
```

Activar el entorno en Windows:

```bash
.venv\Scripts\activate
```

En Linux o macOS:

```bash
source .venv/bin/activate
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución

Desde la carpeta principal del proyecto:

```bash
python run_pipeline.py
```

También es posible ejecutar cada etapa por separado:

```bash
python src/ingesta_churn.py
python src/procesamiento.py
python src/database.py
python src/train.py
```

El entrenamiento utiliza una división estratificada del 80 % para entrenamiento y 20 % para prueba, y una búsqueda de hiperparámetros mediante GridSearchCV con cinco particiones.

## Resultados del modelo

Resultados obtenidos en una ejecución completa del pipeline en Google Colab:

| Métrica | Resultado |
|---|---:|
| Accuracy | 75,20 % |
| Precision | 52,17 % |
| Recall | 80,21 % |
| F1-score | 63,22 % |

Mejores hiperparámetros encontrados:

- `C = 10`
- `class_weight = balanced`

Matriz de confusión:

| Real / Predicho | No Churn | Churn |
|---|---:|---:|
| No Churn | 758 | 275 |
| Churn | 74 | 300 |

El modelo identificó correctamente 300 de los 374 clientes que abandonaron el servicio en el conjunto de prueba.

El Recall se priorizó para reducir la cantidad de clientes que abandonan sin ser detectados. Esta elección aumenta la detección de posibles bajas, aunque también produce falsas alarmas.

Las métricas pueden variar ligeramente entre ejecuciones.

## Archivos generados

Después de ejecutar el pipeline se generan:

- `data/churn_procesado.parquet`: datos limpios y transformados.
- `data/churn.db`: base de datos SQLite.
- `models/modelo_churn.joblib`: pipeline de Machine Learning entrenado.
- `results/metricas.json`: métricas y mejores hiperparámetros.

## Ingesta adicional desde API

El proyecto incluye también `src/ingesta.py`, que consulta la API pública JSONPlaceholder y guarda un archivo `data/data_extracted.json` con los campos `id`, `name`, `email` y `city`.

Para ejecutar esta ingesta independiente:

```bash
python src/ingesta.py
```

La URL predeterminada se documenta en `.env.example` y puede configurarse mediante la variable de entorno `API_URL`.

**Limitación:** esta ingesta desde API es una demostración independiente. El modelo de Churn se entrena con el dataset CSV de Telco Customer Churn, no con los registros obtenidos de JSONPlaceholder.

## Alcance de la integración y limitaciones

El proyecto incluye dos componentes de ingesta:

1. Una ingesta desde la API pública JSONPlaceholder, implementada en `src/ingesta.py`, que extrae y almacena datos de usuarios en formato JSON.

2. Una carga del dataset Telco Customer Churn, implementada en `src/ingesta_churn.py`, que proporciona los datos utilizados por el pipeline principal de Machine Learning.

El pipeline de Churn integra el procesamiento con Polars y DuckDB, la persistencia en SQLite mediante SQLAlchemy 2.0 y el entrenamiento de un modelo de regresión logística optimizado con GridSearchCV.

Ambos componentes de ingesta fueron probados en Google Colab. Sin embargo, la salida de la API JSONPlaceholder no alimenta actualmente el modelo de Churn, debido a que los conjuntos de datos tienen estructuras y objetivos diferentes.

Como mejora futura, se plantea incorporar una API que proporcione datos compatibles con el problema de predicción de abandono, permitiendo integrar todas las etapas en un único flujo automatizado.


## Validación realizada

El flujo principal se ejecutó en Google Colab, verificando:

- Lectura del CSV original.
- Procesamiento y generación de Parquet.
- Persistencia y consulta de 7.032 registros en SQLite.
- Entrenamiento con GridSearchCV.
- Evaluación y generación de archivos de salida.

El procedimiento principal de instalación y ejecución fue validado en un cuaderno nuevo de Google Colab, clonando el repositorio desde GitHub, instalando las dependencias mediante `requirements.txt` y ejecutando `python run_pipeline.py`. El pipeline finalizó correctamente.
