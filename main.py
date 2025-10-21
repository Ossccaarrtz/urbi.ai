from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from services.firebase_service import get_zonas, save_simulacion
from services.scoring_service import calcular_urbi_score
from services.n8n_service import trigger_n8n
from models.zona_model import Zona
from routes.plusvalia_route import router as plusvalia_router

# === Inicializar aplicación ===
app = FastAPI(title="URBI.AI Backend", version="1.0")

# === Configurar CORS ===
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# === RUTAS PRINCIPALES ===

@app.get("/")
def root():
    return {"status": "URBI Backend activo"}

@app.get("/api/zonas")
def listar_zonas():
    """Devuelve la lista de zonas desde Firestore."""
    return get_zonas()

@app.post("/api/simulacion")
def simular_inversion(zona: Zona):
    """Calcula score, guarda simulación y notifica a n8n."""
    resultado = calcular_urbi_score(zona)
    save_simulacion(resultado)
    trigger_n8n(resultado)
    return resultado

# === Registrar ruta de plusvalía ===
app.include_router(plusvalia_router)
