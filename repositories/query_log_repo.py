from app.db.mongo import query_logs_collection

def insert_query_log(log_data):
    return query_logs_collection.insert_one(log_data)


def get_user_logs(user_id):
    return list(query_logs_collection.find({"user_id": user_id}))
