from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return "Esta es mi API"

@app.get("/vuelos")
def seleccionar_vuelo():
    return {"mensaje": "seleccionar vuelo"}

@app.get("/horario")
def ver_horarios():
    return {"mensaje": "Ver los horarios de vuelo"}

@app.post("/vuelos")
def reservar_vuelo():
    return {"mensaje": "Vuelo reservado"}
    
@app.post("/pago")
def pagar_vuelo():
    return {"mensaje": "Pagar vuelo"}
    
@app.delete("/vuelos/cancelar")
def cancelar_vuelo():
    return {"mensaje": "Vuelo cancelado"}
