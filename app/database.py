from pymongo import MongoClient
import os
from dotenv import load_dotenv


load_dotenv()


MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
MONGO_DB = os.getenv("MONGO_DB", "shopping_db")
MONGO_COLLECTION = os.getenv("MONGO_COLLECTION", "items")


_client = None
_db = None
_collection = None




def get_client():
global _client
if _client is None:
_client = MongoClient(MONGO_URI)
return _client




def get_db():
global _db
if _db is None:
_db = get_client()[MONGO_DB]
return _db




def get_collection():
global _collection
if _collection is None:
_collection = get_db()[MONGO_COLLECTION]
return _collection