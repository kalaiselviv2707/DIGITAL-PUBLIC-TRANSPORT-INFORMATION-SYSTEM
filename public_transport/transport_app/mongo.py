from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["transport_db"]

routes = db["routes"]
feedback = db["feedback"]