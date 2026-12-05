# ETL SuperFresco
Estud: Juan Camilo Otero
# CARLOS DUVAN MUÑOZ CANO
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

Primero se crea un entorno virtual (una "caja" de librerias propia del
proyecto, para que no choque con otros), se activa, y recien ahi se instalan
las librerias y se corre:

```
python -m venv .venv             # 1. crear el entorno (carpeta .venv)
.venv\Scripts\Activate.ps1       # 2. activarlo (Windows PowerShell)
pip install -r requirements.txt  # 3. instalar las librerias
python main.py                   # 4. correr el ETL
```

En Mac o Linux el paso 2 es `source .venv/bin/activate`. Para salir del
entorno: `deactivate`.

Alternativa moderna y mas rapida: [uv](https://docs.astral.sh/uv/). Los pasos
1 a 3 se reducen a `uv venv` y `uv pip install -r requirements.txt`.

El resultado queda en `salida/ingreso_por_categoria.csv`.

José Geovanny Angulo Imbachi -HOY: America 2 - 0 Casi

Luis Esteban Ordoñez Erazo
