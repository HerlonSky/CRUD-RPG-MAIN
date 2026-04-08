from pydantic import BaseModel

class Personagem(BaseModel):
    nome: str
    classe: str  # Ex: Guerreiro, Mago, Arqueiro
    raridade: str # Ex: Comum, Raro, Lendário
    nivel: int
    