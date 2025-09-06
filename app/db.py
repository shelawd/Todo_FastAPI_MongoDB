from pymongo import MongoClient

#URL MongoDB (bisa diambil dari .env, saat ini pakai localhost)
MONGO_URL = "mongodb://localhost:27017/"
DB_NAME = "todo_db"

client = MongoClient(MONGO_URL)
db = client[DB_NAME]

# Collection untuk todos
todo_collection = db["todos"]