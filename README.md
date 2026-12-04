# ETL SuperFresco

Pipeline ETL de ejemplo en Python para el Modulo 3 (Bases de Datos
Estructuradas y No Estructuradas). Lee las ventas de SuperFresco desde un CSV,
las resume por categoria y escribe el resultado.

## Como se organiza

```
etl_superfresco/
├── main.py            # punto de entrada: orquesta todo
├── src/               # el codigo del pipeline, un archivo por paso
│   ├── extraer.py     # E: leer los datos crudos
│   ├── transformar.py # T: limpiar y resumir
│   └── cargar.py      # L: guardar el resultado
├── datos/             # datos de entrada
│   └── ventas.csv
├── salida/            # resultados generados (no se versiona)
├── requirements.txt   # librerias que necesita el proyecto
└── .gitignore         # que NO debe guardar git
```

## Como correrlo

```
pip install -r requirements.txt
python main.py
```

El resultado queda en `salida/ingreso_por_categoria.csv`.
