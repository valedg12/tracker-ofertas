from fastapi import FastAPI
import requests
import sqlite3 

app = FastAPI()


def inicializar_db():
    
    conexion = sqlite3.connect("ofertas.db")
    cursor = conexion.cursor()
    

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS historial (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            juego TEXT,
            precio TEXT,
            descuento TEXT,
            fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conexion.commit()
    conexion.close()


inicializar_db()

@app.get("/")
def raiz():
    return {"mensaje": "¡El radar de ofertas está encendido y la DB lista!"}

@app.get("/api/ofertas/{juego}")
def buscar_ofertas_reales(juego: str):
    url_api = f"https://www.cheapshark.com/api/1.0/deals?title={juego}&exact=0"
    respuesta = requests.get(url_api)
    datos = respuesta.json()
    return datos[:5]

from pydantic import BaseModel

class Oferta(BaseModel):
    juego: str
    precio: str
    descuento: str

@app.post("/api/guardar")
def guardar_oferta(oferta: Oferta):
    conexion = sqlite3.connect("ofertas.db")
    cursor = conexion.cursor()
    

    cursor.execute(
        "INSERT INTO historial (juego, precio, descuento) VALUES (?, ?, ?)", 
        (oferta.juego, oferta.precio, oferta.descuento)
    )
    conexion.commit()
    conexion.close()
    
    return {"mensaje": f"¡Se guardó el precio de {oferta.juego} en el historial!"}

@app.get("/api/historial")
def ver_historial():
    conexion = sqlite3.connect("ofertas.db")
    
    conexion.row_factory = sqlite3.Row 
    cursor = conexion.cursor()
    
    cursor.execute("SELECT * FROM historial")
    registros = cursor.fetchall()
    
    conexion.close()
    
    return registros