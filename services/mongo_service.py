from pymongo import MongoClient
import os
from datetime import datetime

client = MongoClient(os.getenv("MONGO_URI"))
db = client["insurance_ai"]

policies_col = db["policies"]
logs_col = db["query_logs"]


def save_policy(data):
    data["created_at"] = datetime.utcnow()
    policies_col.insert_one(data)


def log_query(data):
    data["created_at"] = datetime.utcnow()
    logs_col.insert_one(data)
