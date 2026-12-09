"""Entrenamiento (HECHO), carga y prediccion del modelo.

El modelo se guarda como un unico joblib con un diccionario:
    {"modelo": Pipeline, "variables": [...], "version": "1.0.0"}
"""
from pathlib import Path

import joblib
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from gimnasio.config import RUTA_DATOS, RUTA_MODELO, SEMILLA, VERSION_MODELO
from gimnasio.datos import OBJETIVO, VARIABLES, cargar_datos, codificar, limpiar
from gimnasio.schemas import PrediccionSalida, SocioEntrada

UMBRAL_MEDIO = 0.3
UMBRAL_ALTO = 0.6


def entrenar(ruta=RUTA_DATOS):
    """Lee, limpia y codifica el CSV, entrena el modelo y devuelve (modelo, metricas) (HECHO)."""
    limpio = limpiar(cargar_datos(ruta))
    X = codificar(limpio)
    y = limpio[OBJETIVO].astype(int)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=SEMILLA, stratify=y
    )
    modelo = Pipeline([("escalado", StandardScaler()), ("clasificador", LogisticRegression())])
    modelo.fit(X_train, y_train)
    metricas = {"filas": len(limpio), "f1": round(f1_score(y_test, modelo.predict(X_test)), 4)}
    return modelo, metricas


def guardar(modelo, ruta=RUTA_MODELO) -> Path:
    """Guarda el payload en `ruta` creando la carpeta si hace falta (HECHO)."""
    ruta = Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump({"modelo": modelo, "variables": VARIABLES, "version": VERSION_MODELO}, ruta)
    return ruta


def main():
    """Entrena y guarda el modelo: uv run python -m gimnasio.modelo (HECHO)."""
    modelo, metricas = entrenar()
    print("Metricas:", metricas)
    print("Modelo guardado en", guardar(modelo))


def cargar_modelo(ruta=RUTA_MODELO) -> dict:
    # DONE TODO C2
    #pass
    modelo = joblib.load(ruta)
    return modelo


def clasificar_riesgo(probabilidad: float) -> str:
    # DONE TODO C2
    #pass
    #devuelve "bajo" si es menor que UMBRAL_MEDIO (0,3), 
    # "medio" si es menor que UMBRAL_ALTO (0,6) y "alto" en el resto.
    if probabilidad < UMBRAL_MEDIO:
        return "bajo"
    elif probabilidad < UMBRAL_ALTO:
        return "medio"
    else:
        return "alto"


"""
predecir(entrada, payload):
convierte la entrada en un DataFrame de una fila:
pásalo por codificar() (la misma función del entrenamiento);
devuelve un PrediccionSalida con la probabilidad redondeada
 a 4 decimales, el riesgo de clasificar_riesgo() y la version del modelo`.
"""
def predecir(entrada: SocioEntrada, payload: dict) -> PrediccionSalida:
    # TODO C2
    #pass

    fila = codificar(entrada.model_dump())
    probabilidad = clasificar_riesgo(payload["probabilidad"])
    #df = codificar(fila)
    #{"modelo": <modelo de sklearn>, "variables": [...], "version": "1.0.0"}
    PrediccionSalida(probabilidad_baja=probabilidad, )





if __name__ == "__main__":
    main()
