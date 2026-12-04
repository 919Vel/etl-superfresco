"""Paso L del ETL: cargar. Guarda el resultado en la carpeta de salida."""
from pathlib import Path


def cargar(resumen, ruta_salida):
    # Crea la carpeta de salida si no existe.
    Path(ruta_salida).parent.mkdir(parents=True, exist_ok=True)
    # Escribe el resumen como un CSV nuevo.
    resumen.to_csv(ruta_salida, index=False)
    print(f"[cargar] resultado escrito en {ruta_salida}")
