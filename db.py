from http import client
from pymongo import MongoClient
def get_db():
    client = MongoClient("mongodb://localhost:27017/")
    return client["TUFAN_db"]
def get_users_collection():
    return get_db()["users"]
