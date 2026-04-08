from fastapi import FastAPI
from routes import router

app = FastAPI(title="RPG Hero Manager", version="1.0.0")
app.include_router(router)

@app.get("/")
def home():
    return {"status": "Sistema de Gestão de Heróis Online ⚔️"}