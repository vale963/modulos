from pydantic import BaseModel

class Usuario(BaseModel):
    nombre:str
    correo:str
    contraseña:str
    rol:str


class ChatMensaje(BaseModel):
    id_paciente:int
    mensaje:str