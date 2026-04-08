from pymongo import MongoClient
import os

MONGO_URL = os.getenv("MONGO_URL", "mongodb://mongodb:27017")

client = MongoClient(MONGO_URL)
db = client["rpg_db"]
personagens_collection = db["personagens"]
