from google.adk.tools import tool
from services.pinecone_service import query_index


@tool
def retrieve_chunks(question: str):
    results = query_index(question)

    return [
        {
            "text": r["metadata"]["text"],
            "s3_url": r["metadata"]["s3_url"]
        }
        for r in results
    ]
