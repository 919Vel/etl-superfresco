"""Paso E del ETL: extraer. Lee los datos crudos desde el CSV."""
import pandas as pd


def extraer(ruta_csv):
    # Lee el archivo CSV y lo devuelve como un DataFrame (una tabla en memoria).
    df = pd.read_csv(ruta_csv)
    print(f"[extraer] {len(df)} filas leidas de {ruta_csv}")
    return df
