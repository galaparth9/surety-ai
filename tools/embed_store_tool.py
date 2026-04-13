from google.adk.tools import tool
from openai import OpenAI
from pinecone import Pinecone
import os
from services.mongo_service import save_policy
from app.models.policy_model import create_policy_model
from app.repositories.policy_repo import insert_policy


client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index = pc.Index("insurance-ai")


@tool
def embed_and_store(data: dict):
    chunks = data["chunks"]
    policy_id = data["policy_id"]
    s3_url = data["s3_url"]

    vectors = []

    for i, chunk in enumerate(chunks):
        emb = client.embeddings.create(
            model="text-embedding-3-small",
            input=chunk
        )

        vectors.append({
            "id": f"{policy_id}_{i}",
            "values": emb.data[0].embedding,
            "metadata": {
                "text": chunk,
                "policy_id": policy_id,
                "s3_url": s3_url
            }
        })
    
        policy_doc = create_policy_model(
            policy_id,
            "demo_user",
            s3_url,
            len(vectors)
        )

        insert_policy(policy_doc)

    index.upsert(vectors)

    save_policy({
        "_id": policy_id,
        "user_id": "demo_user",  # replace later with auth
        "s3_url": s3_url,
        "chunks_count": len(vectors),
        "status": "processed"
    })

    return {
        "policy_id": policy_id,
        "s3_url": s3_url,
        "chunks_stored": len(vectors)
    }
