from pymongo import MongoClient

client = MongoClient("mongodb://mongodb:27017")

db = client["aula_backend"]

user_collection = db["users"]