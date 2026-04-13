from pydantic import BaseModel

class QueryResponse(BaseModel):
    answer: str
    document_url: str