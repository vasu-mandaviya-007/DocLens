from pymongo import MongoClient

from app.core.config import settings  

_client = MongoClient(settings.MONGO_URI)  # apne config ka asli naam use karo
collection = _client[settings.DB_NAME]["notebook_chunks"]  # same