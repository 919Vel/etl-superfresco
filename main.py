"""Punto de entrada del ETL de SuperFresco.

Se ejecuta con:  python main.py
Orquesta los tres pasos: extraer -> transformar -> cargar.
"""
from src.extraer import extraer
from src.transformar import transformar
from src.cargar import cargar

ENTRADA = "datos/ventas.csv"
SALIDA = "salida/ingreso_por_categoria.csv"


def main():
    df = extraer(ENTRADA)          # E: leer el CSV crudo
    resumen = transformar(df)      # T: limpiar y resumir
    cargar(resumen, SALIDA)        # L: guardar el resultado
    top = resumen.iloc[0]          # la 1a fila: la categoria con mas ingreso
    print(f"Categoria lider: {top['categoria']} ({top['valor']})")
    print("ETL terminado.")


if __name__ == "__main__":
    # Esto solo corre cuando ejecutas  python main.py  directamente,
    # no cuando otro archivo importa este modulo.
    main()
