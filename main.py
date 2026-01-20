from fastapi import FastAPI
from typing import List, Optional
from uuid import UUID, uuid4
from model import Genero, Role, Usuario

app = FastAPI()


db: List[Usuario] = [
    Usuario(
        id = uuid4(),
        primerNombre="Mich",
        apellido = "Castro",
        genero = Genero.femenino,
        roles = [Role.user]
    ),
    Usuario(
        id = uuid4(),
        primerNombre="ppyo",
        apellido = "garcia",
        genero = Genero.masculino,
        roles = [Role.user]
    ),
    Usuario(
        id = uuid4(),
        primerNombre="obed",
        apellido = "guzman",
        genero = Genero.otro,
        roles = [Role.user]
    )
]

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/api/v1/users")
async def get_users():
    return db

@app.get("/api/v1/users/{user_id}")
async def get_user(user_id: UUID):
    for user in db:
        if user.id == user_id:
            return user
    return {"error": "Usuario no encontrado"}

@app.delete("/api/v1/users/{user_id}")
async def delete_user(user_id: UUID):
    for index, user in enumerate(db):
        if user.id == user_id:
            db.pop(index)
            return {"message": "Usuario eliminado correctamente"}
    return {"error": "Usuario no encontrado"}

@app.put("/api/v1/users/{user_id}")
async def update_user(
    user_id: UUID,
    primerNombre: Optional[str] = None,
    apellido: Optional[str] = None,
    genero: Optional[Genero] = None,
    roles: Optional[List[Role]] = None
):
    for user in db:
        if user.id == user_id:
            if primerNombre is not None:
                user.primerNombre = primerNombre
            if apellido is not None:
                user.apellido = apellido
            if genero is not None:
                user.genero = genero
            if roles is not None:
                user.roles = roles
            return {"message": "Usuario actualizado", "user": user}

    return {"error": "Usuario no encontrado"}
