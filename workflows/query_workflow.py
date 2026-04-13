from agents.insurance_agent import insurance_agent
from services.mongo_service import log_query
from app.models.query_log_model import create_query_log_model
from app.repositories.query_log_repo import insert_query_log

def run_query(question: str, user_id="demo_user"):
    q_emb = embed(question)

    results = index.query(vector=q_emb, top_k=5, include_metadata=True)

    chunks = [r["metadata"]["text"] for r in results["matches"]]

    context = "\n".join(chunks)

    response, tokens, cost, latency = ask_llm(question, context)

    answer = response.choices[0].message.content

    log_query({
        "user_id": user_id,
        "policy_id": results["matches"][0]["metadata"]["policy_id"],
        "question": question,
        "answer": answer,
        "tokens": tokens,
        "cost": cost,
        "latency_ms": latency,
        "sources": [m["id"] for m in results["matches"]]
    })

    log_doc = create_query_log_model(
        user_id,
        policy_id,
        question,
        answer,
        tokens,
        cost,
        latency,
        sources
    )

    insert_query_log(log_doc)

    return {
        "answer": answer,
        "document_url": results["matches"][0]["metadata"]["s3_url"]
    }


def run_query(question: str):
    response = insurance_agent.run({
        "question": question
    })

    return response
