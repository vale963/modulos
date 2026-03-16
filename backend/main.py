from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# importar routers
from backend.routers import usuarios
from backend.routers import chat
from backend.routers import psicologo

app = FastAPI(
    title="API Shalva",
    description="API de apoyo emocional para pacientes y psicólogos",
    version="1.0"
)

# permitir conexión con frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# registrar routers
app.include_router(usuarios.router)
app.include_router(chat.router)
app.include_router(psicologo.router)

# ruta de prueba
@app.get("/")
def inicio():
    return {"mensaje": "API Shalva funcionando"}