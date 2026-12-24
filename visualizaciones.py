from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv('living (6) (3).csv')
col_pais = "Countries"
col_costo = "Cost of living, 2017"
col_continente = "Continent"

df[col_costo] = pd.to_numeric(df[col_costo], errors="coerce")
df_clean = df.dropna(subset=[col_pais, col_costo]).copy()

out_dir = Path("outputs")
out_dir.mkdir(exist_ok=True)

top_10_alto = df_clean.nlargest(10, col_costo).sort_values(col_costo, ascending=True)

plt.figure(figsize=(10, 6))
plt.barh(top_10_alto[col_pais], top_10_alto[col_costo])
plt.title("Top 10 países con el costo de vida más alto (2017)")
plt.xlabel("Costo de vida (2017)")
plt.ylabel("País")
plt.tight_layout()
plt.savefig(out_dir / "top_10_alto.png", dpi=300)
plt.close()

top_10_bajo = df_clean.nsmallest(10, col_costo).sort_values(col_costo, ascending=False)

plt.figure(figsize=(10, 6))
plt.barh(top_10_bajo[col_pais], top_10_bajo[col_costo])
plt.title("Top 10 países con el costo de vida más bajo (2017)")
plt.xlabel("Costo de vida (2017)")
plt.ylabel("País")
plt.tight_layout()
plt.savefig(out_dir / "top_10_bajo.png", dpi=300)
plt.close()

print("Valores únicos en Continent:", df_clean[col_continente].dropna().unique())

america = df_clean[
    df_clean[col_continente]
    .astype(str)
    .str.contains("America|América", case=False, na=False)
].sort_values(col_costo, ascending=True)

plt.figure(figsize=(10, max(6, len(america) * 0.28)))
plt.barh(america[col_pais], america[col_costo])
plt.title("Costo de vida de los países de América (2017)")
plt.xlabel("Costo de vida (2017)")
plt.ylabel("País")
plt.tight_layout()
plt.savefig(out_dir / "america_costo_vida.png", dpi=300)
plt.close()

print("Gráficos guardados en:", out_dir.resolve())