from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd

app = FastAPI(title="URBI.AI Backend", version="1.1")

# === CORS para permitir conexión con el frontend ===
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# === Ruta base de prueba ===
@app.get("/")
def root():
    return {"status": "URBI Backend activo"}


# === Cargar el CSV de plusvalía ===
PLUSVALIA_FILE = "data/plusvalia_por_colonia.csv"

try:
    df_plusvalia = pd.read_csv(PLUSVALIA_FILE)
except Exception as e:
    print(f"⚠️ Error al cargar archivo de plusvalía: {e}")
    df_plusvalia = pd.DataFrame(columns=["alcaldia", "colonia", "valor_promedio_m2", "plusvalia_score"])


# === Endpoint principal ===
@app.get("/api/plusvalia")
def obtener_plusvalia(
    colonia: str | None = Query(default=None, description="Nombre de la colonia (opcional)"),
    alcaldia: str | None = Query(default=None, description="Nombre de la alcaldía (opcional)")
):
    """
    Devuelve la plusvalía promedio por colonia y alcaldía.
    Puedes filtrar por colonia, alcaldía o dejar ambos vacíos para obtener todo el dataset.
    """

    if df_plusvalia.empty:
        return {"error": "No se encontró información de plusvalía."}

    data = df_plusvalia.copy()

    # Filtros dinámicos
    if colonia:
        data = data[data["colonia"].str.contains(colonia, case=False, na=False)]
    if alcaldia:
        data = data[data["alcaldia"].str.contains(alcaldia, case=False, na=False)]

    # Resultado JSON ordenado por plusvalía
    data = data.sort_values(by="plusvalia_score", ascending=False)

    return data.to_dict(orient="records")
