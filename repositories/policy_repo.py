from app.db.mongo import policies_collection


def insert_policy(policy_data):
    return policies_collection.insert_one(policy_data)


def get_policy(policy_id):
    return policies_collection.find_one({"_id": policy_id})


def get_user_policies(user_id):
    return list(policies_collection.find({"user_id": user_id}))
