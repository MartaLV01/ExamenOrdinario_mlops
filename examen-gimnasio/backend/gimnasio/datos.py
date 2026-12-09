"""Lectura, limpieza y codificacion de los datos de socios.

Las mismas funciones se usan al ENTRENAR (sobre el CSV) y al PREDECIR (sobre
una fila que llega a la API): asi el modelo siempre recibe los datos
preparados de la misma forma.
"""
import pandas as pd

# cargar_datos(ruta): lee el CSV con pandas y devuelve el DataFrame. 
# Antes de devolverlo, recorre la lista COLUMNAS_OBLIGATORIAS y, 
# si alguna columna no está en el DataFrame,
# lanza un ValueError (el mensaje lo eliges tú).

OBJETIVO = "baja"
COLUMNAS_OBLIGATORIAS = [
    "edad",
    "meses_antiguedad",
    "visitas_mes",
    "plan",
    "cuota_mensual",
    "entrenador_personal",
    "quejas_ultimo_anio",
    OBJETIVO,
]
COLUMNAS_CON_NULOS = ["visitas_mes", "cuota_mensual"]
PLANES = {"basico": 0, "estandar": 1, "premium": 2}
SI_NO = {"no": 0, "si": 1}
# Orden exacto de columnas que recibe el modelo
VARIABLES = [
    "edad",
    "meses_antiguedad",
    "visitas_mes",
    "plan",
    "cuota_mensual",
    "entrenador_personal",
    "quejas_ultimo_anio",
]


def cargar_datos(ruta) -> pd.DataFrame:
    #DONE ->  TODO B1
    #pass
    #csv_cargado = pd.read_csv("data/socios_gimnasio.csv")
    csv_cargado = pd.read_csv(ruta)
    columnas = csv_cargado.columns
    for col in COLUMNAS_OBLIGATORIAS:
        if col not in columnas:
            raise ValueError(f"Falta la columna {col}")

    return csv_cargado

def normalizar_texto(valor) -> str:
    # DONE -> TODO B2
    #pass
    # normalizar_texto(valor) devuelve el texto sin espacios
    # en los extremos y en minúsculas: " PREMIUM " → "premium".
    valor_normalized = valor.strip().lower()
    return valor_normalized

#limpiar(datos) trabaja sobre una copia del DataFrame 
# (el original no debe cambiar), sigue este orden y devuelve la copia:
    #quita las filas sin valor en baja (la constante OBJETIVO);
    #recorre COLUMNAS_CON_NULOS, y rellena los nulos de cada columna con su mediana;
    #normaliza las columnas plan y entrenador_personal con normalizar_texto.
def limpiar(datos: pd.DataFrame) -> pd.DataFrame:
    # TODO B2
    #pass
    datos_copia = datos.copy()
    datos_copia_columnas = datos_copia.columns

    for col in COLUMNAS_CON_NULOS:
        #if col not in datos_copia_columnas:
        mean = datos_copia[col].mean
        datos_copia.fillna({col: mean}, inplace=True)

    #datos_copia["plan"] = normalizar_texto(datos_copia["plan"])
    #datos_copia["entrenador_persona"] = normalizar_texto(datos_copia["entrenador_persona"])
    
    return datos_copia

#codificar(datos): convierte los textos en números y 
# devuelve solo las columnas de VARIABLES, en ese orden.
#  La conversión de plan ya está hecha en el código 
# (basico → 0, estandar → 1, premium → 2). 
# Tú haz la de entrenador_personal con el diccionario SI_NO 
# (no → 0, si → 1), igual que la de plan, y devuelve codificado[VARIABLES].
def codificar(datos: pd.DataFrame) -> pd.DataFrame:
    codificado = datos.copy()
    codificado["plan"] = codificado["plan"].replace(PLANES).astype(int)
    # DONE TODO B3
    #pass
    codificado["entrenador_personal"] = codificado["entrenador_personal"].replace(SI_NO).astype(int)

    return codificado[VARIABLES]

