from datetime import datetime


def create_query_log_model(
    user_id,
    policy_id,
    question,
    answer,
    tokens,
    cost,
    latency,
    sources
):
    return {
        "user_id": user_id,
        "policy_id": policy_id,
        "question": question,
        "answer": answer,
        "tokens": tokens,
        "cost": cost,
        "latency_ms": latency,
        "sources": sources,
        "created_at": datetime.utcnow()
    }
