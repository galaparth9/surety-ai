from datetime import datetime


def create_policy_model(policy_id, user_id, s3_url, chunks_count):
    return {
        "_id": policy_id,
        "user_id": user_id,
        "s3_url": s3_url,
        "chunks_count": chunks_count,
        "status": "processed",
        "created_at": datetime.utcnow()
    }
