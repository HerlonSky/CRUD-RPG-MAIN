from fastapi import APIRouter, HTTPException
from bson import ObjectId
from database import personagens_collection
from schemas import Personagem

router = APIRouter()

# CREATE - Cadastrar um novo personagem
@router.post("/personagens", status_code=201)
def criar_personagem(personagem: Personagem):
    res = personagens_collection.insert_one(personagem.model_dump())
    return {"id": str(res.inserted_id), "mensagem": "Personagem criado com sucesso!"}

# READ ALL - Listar todos os personagens
@router.get("/personagens")
def listar_personagens():
    personagens = []
    for p in personagens_collection.find():
        p["_id"] = str(p["_id"])
        personagens.append(p)
    return personagens

# READ ONE - Buscar um personagem pelo ID
@router.get("/personagens/{p_id}")
def buscar_personagem(p_id: str):
    try:
        obj_id = ObjectId(p_id)
    except Exception:
        raise HTTPException(status_code=400, detail="ID inválido")

    personagem = personagens_collection.find_one({"_id": obj_id})
    if not personagem:
        raise HTTPException(status_code=404, detail="Personagem não encontrado")

    personagem["_id"] = str(personagem["_id"])
    return personagem

# UPDATE - Atualizar um personagem pelo ID
@router.put("/personagens/{p_id}")
def atualizar_personagem(p_id: str, personagem: Personagem):
    try:
        obj_id = ObjectId(p_id)
    except Exception:
        raise HTTPException(status_code=400, detail="ID inválido")

    res = personagens_collection.update_one(
        {"_id": obj_id},
        {"$set": personagem.model_dump()}
    )

    if res.matched_count == 0:
        raise HTTPException(status_code=404, detail="Personagem não encontrado")

    return {"mensagem": "Personagem atualizado com sucesso!"}

# DELETE - Remover um personagem pelo ID
@router.delete("/personagens/{p_id}")
def deletar_personagem(p_id: str):
    try:
        obj_id = ObjectId(p_id)
    except Exception:
        raise HTTPException(status_code=400, detail="ID inválido")

    res = personagens_collection.delete_one({"_id": obj_id})

    if res.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Personagem não encontrado")

    return {"mensagem": "Personagem removido com sucesso!"}