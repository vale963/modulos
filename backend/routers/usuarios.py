from fastapi import APIRouter
from backend.database import cursor, conexion
from backend.models import Usuario

router = APIRouter()

@router.post("/registro")
def registrar(usuario: Usuario):

    cursor.execute("""
    INSERT INTO Usuarios(nombre,correo,contraseña,rol)
    VALUES (?,?,?,?)
    """,
    usuario.nombre,
    usuario.correo,
    usuario.contraseña,
    usuario.rol
    )

    conexion.commit()

    return {"mensaje": "Usuario registrado"}