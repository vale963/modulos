from fastapi import APIRouter
from backend.database import cursor

router = APIRouter()

@router.get("/conversaciones/{id_paciente}")

def ver_conversaciones(id_paciente:int):

    cursor.execute("""
    SELECT mensaje_usuario,respuesta_chatbot,fecha
    FROM Conversaciones
    WHERE id_paciente = ?
    """, id_paciente)

    datos = cursor.fetchall()

    resultado = []

    for fila in datos:
        resultado.append({
            "mensaje":fila[0],
            "respuesta":fila[1],
            "fecha":str(fila[2])
        })

    return resultado