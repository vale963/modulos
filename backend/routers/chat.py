from fastapi import APIRouter
from backend.database import cursor, conexion
from backend.models import ChatMensaje

router = APIRouter()

@router.post("/chat")

def chat(data:ChatMensaje):

    respuesta = "Estoy aquí para escucharte."

    cursor.execute("""
    INSERT INTO Conversaciones(id_paciente,mensaje_usuario,respuesta_chatbot)
    VALUES (?,?,?)
    """,
    data.id_paciente,
    data.mensaje,
    respuesta
    )

    conexion.commit()

    return {"respuesta":respuesta}