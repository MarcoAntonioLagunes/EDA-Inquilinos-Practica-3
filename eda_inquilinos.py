from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import unicodedata

RUTA = Path(__file__).with_name("ds_inquilinos_ruido.csv")
SALIDA = Path(__file__).with_name("figuras")
SALIDA.mkdir(exist_ok=True)

df = pd.read_csv(RUTA)
df.columns = df.columns.str.strip().str.lower()

def sin_acentos(valor):
    return "".join(c for c in unicodedata.normalize("NFKD", str(valor)) if not unicodedata.combining(c))

for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].map(lambda x: sin_acentos(str(x).strip().lower()) if pd.notna(x) else x)
    df[col] = df[col].replace(r"^\\s*(\\?|-)\\s*$", np.nan, regex=True)
    df[col] = df[col].replace(r"(?i)^\\s*sin dato\\s*$", np.nan, regex=True)

if "horario" in df.columns:
    df["horario"] = df["horario"].replace({"ma√±ana": "manana", "mañana": "manana"})

df["presupuesto_renta"] = pd.to_numeric(
    df["presupuesto_renta"].astype("string").str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False).str.strip(), errors="coerce"
)
for col in ["edad", "horas_sueno"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df.loc[~df["edad"].between(18, 70), "edad"] = np.nan
df.loc[~df["horas_sueno"].between(3, 12), "horas_sueno"] = np.nan
q1, q3 = df["presupuesto_renta"].quantile([.25, .75])
iqr = q3 - q1
df.loc[(df["presupuesto_renta"] < q1 - 3*iqr) |
       (df["presupuesto_renta"] > q3 + 3*iqr), "presupuesto_renta"] = np.nan

df = df.drop_duplicates().drop_duplicates(subset="id_inquilino", keep="first")
for col in df.select_dtypes(include=np.number).columns:
    df[col] = df[col].fillna(df[col].median())
for col in df.select_dtypes(exclude=np.number).columns:
    moda = df[col].mode(dropna=True)
    if len(moda):
        df[col] = df[col].fillna(moda.iloc[0])

print("Dimensiones del conjunto limpio:", df.shape)
print("\\nEstadísticos:")
print(df[["edad", "presupuesto_renta", "horas_sueno"]].describe())

# Gráfica de música
df["musica_tipo"].value_counts().sort_values().plot(kind="barh")
plt.title("Tipo de música preferido")
plt.xlabel("Número de inquilinos")
plt.tight_layout()
plt.savefig(SALIDA / "musica_tipo.png", dpi=150)
plt.close()

# Pregunta 21: renta mediana por nivel educativo
p21 = df.groupby("nivel_educativo", observed=True)["presupuesto_renta"].median().sort_values()
print("\\nPregunta 21: renta mediana por nivel educativo")
print(p21)
p21.plot(kind="bar")
plt.title("Pregunta 21. Renta mediana por nivel educativo")
plt.xlabel("Nivel educativo")
plt.ylabel("Renta mediana")
plt.xticks(rotation=25, ha="right")
plt.tight_layout()
plt.savefig(SALIDA / "p21.png", dpi=150)
plt.close()
