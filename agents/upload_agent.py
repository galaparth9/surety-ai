from google.adk.agents import Agent
from tools.upload_tool import upload_to_s3
from tools.extract_tool import extract_text
from tools.chunk_tool import chunk_text
from tools.embed_store_tool import embed_and_store
from tools.sanitize_tool import sanitize_chunks

upload_agent = Agent(
    name="UploadAgent",
    instructions="""
You are responsible for processing insurance documents.

Steps:
1. Upload file to S3
2. Extract text
3. Chunk text
4. Sanitize sensitive data
5. Generate embeddings
6. Store in Pinecone

Return:
- policy_id
- s3_url
- number of chunks stored
""",
    tools=[
        upload_to_s3,
        extract_text,
        chunk_text,
        sanitize_chunks,
        embed_and_store
    ]
)
