from pathlib import Path
import json

import joblib
import pandas as pd
from sqlalchemy import create_engine
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "churn.db"
MODELS_DIR = BASE_DIR / "models"
RESULTS_DIR = BASE_DIR / "results"


def entrenar_modelo():
    if not DB_PATH.exists():
        raise FileNotFoundError(
            "No existe churn.db. Ejecuta primero database.py"
        )

    engine = create_engine(f"sqlite:///{DB_PATH}")

    df = pd.read_sql(
        "SELECT * FROM clientes_churn",
        engine
    )
    engine.dispose()

    X = df.drop(columns=["Churn", "customerID"])
    y = (df["Churn"] == "Yes").astype(int)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )

    numericas = X_train.select_dtypes(
        include=["number"]
    ).columns.tolist()

    categoricas = X_train.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()

    preprocesador = ColumnTransformer([
        ("num", Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler())
        ]), numericas),
        ("cat", Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore"))
        ]), categoricas)
    ])

    modelo = Pipeline([
        ("preprocesador", preprocesador),
        ("clasificador", LogisticRegression(max_iter=2000))
    ])

    parametros = {
        "clasificador__C": [0.01, 0.1, 1, 10],
        "clasificador__class_weight": [None, "balanced"]
    }

    busqueda = GridSearchCV(
        modelo,
        parametros,
        scoring="recall",
        cv=5,
        n_jobs=-1
    )

    busqueda.fit(X_train, y_train)

    modelo_final = busqueda.best_estimator_
    y_pred = modelo_final.predict(X_test)

    metricas = {
        "accuracy": float(accuracy_score(y_test, y_pred)),
        "precision": float(precision_score(y_test, y_pred)),
        "recall": float(recall_score(y_test, y_pred)),
        "f1_score": float(f1_score(y_test, y_pred)),
        "matriz_confusion": confusion_matrix(
            y_test, y_pred
        ).tolist(),
        "mejores_parametros": busqueda.best_params_,
        "recall_validacion": float(busqueda.best_score_)
    }

    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    joblib.dump(
        modelo_final,
        MODELS_DIR / "modelo_churn.joblib"
    )

    with open(
        RESULTS_DIR / "metricas.json",
        "w",
        encoding="utf-8"
    ) as archivo:
        json.dump(metricas, archivo, indent=4)

    print("Entrenamiento completado.")
    print(json.dumps(metricas, indent=4))

    return modelo_final


if __name__ == "__main__":
    entrenar_modelo()
