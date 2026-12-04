"""Paso T del ETL: transformar. Limpia y resume los datos."""


def transformar(df):
    # Quita filas sin valor y asegura que 'valor' sea numerico.
    df = df.dropna(subset=["valor"])
    df["valor"] = df["valor"].astype(int)
    # Agrupa por categoria y suma el ingreso de cada una.
    resumen = (
        df.groupby("categoria")["valor"]
        .sum()
        .reset_index()
        .sort_values("valor", ascending=False)
    )
    print(f"[transformar] {len(resumen)} categorias resumidas")
    return resumen
