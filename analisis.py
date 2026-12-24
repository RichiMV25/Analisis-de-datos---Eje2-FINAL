
import pandas as pd

# 1. Cargar el dataset
df = pd.read_csv('living (6) (3).csv')

col_pais = 'Countries'
col_costo = 'Cost of living, 2017'
col_rank = 'Global rank'

df[col_costo] = pd.to_numeric(df[col_costo], errors='coerce')

filas, columnas = df.shape
print(f"Nro. de Filas: {filas}")
print(f"Nro. de Columnas: {columnas}")

promedio = df[col_costo].mean()
print(f"Costo de vida promedio: {promedio:.2f}")

df_validos = df.dropna(subset=[col_costo])
pais_max = df_validos.loc[df_validos[col_costo].idxmax()]
pais_min = df_validos.loc[df_validos[col_costo].idxmin()]

print(f"País con costo de vida más alto: {pais_max[col_pais]} ({pais_max[col_costo]})")
print(f"País con costo de vida más bajo: {pais_min[col_pais]} ({pais_min[col_costo]})")

peru = df[df[col_pais].astype(str).str.contains('Peru|Perú', case=False, na=False)]

if not peru.empty:
    print(f"Costo de Vida en Perú: {peru[col_costo].values[0]}")
    print(f"Ranking de Perú: {peru[col_rank].values[0]}")
else:
    print("No se encontró a Perú en el dataset.")