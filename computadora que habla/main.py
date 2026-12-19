import random
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

app = FastAPI(title="Chistes Web")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

CHISTES = [
    "¿Qué le dice un bit al otro? Nos vemos en el bus.",
    "¿Por qué el programador se cayó de la escalera? Porque perdió el control de excepciones.",
    "¿Cuál es el colmo de un teclado? Tener espacio y no saber usarlo.",
    "¿Qué hace una computadora en la playa? Navega en la red.",
]


@app.get("/")
def inicio():
    return FileResponse("chistes.html")


@app.get("/chiste")
def obtener_chiste():
    return {"chiste": random.choice(CHISTES)}