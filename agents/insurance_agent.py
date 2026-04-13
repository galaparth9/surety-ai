from google.adk.agents import Agent
from tools.retrieval_tool import retrieve_chunks
from tools.sanitizer_tool import sanitize_chunks
from tools.s3_tool import get_document_url

insurance_agent = Agent(
    name="InsuranceAgent",
    instructions="""
You are an insurance assistant.

Rules:
- ONLY answer from retrieved policy data
- If not found, say "Not found in policy"
- Always include explanation
- Always provide document reference
""",
    tools=[
        retrieve_chunks,
        sanitize_chunks,
        get_document_url
    ]
)
