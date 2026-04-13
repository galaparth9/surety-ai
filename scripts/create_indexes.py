from app.db.mongo import policies_collection, query_logs_collection

policies_collection.create_index("user_id")
query_logs_collection.create_index("user_id")
query_logs_collection.create_index("created_at")
