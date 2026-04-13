from fastapi import APIRouter
from app.schemas.request import QueryRequest
from workflows.query_workflow import run_query

router = APIRouter()


@router.post("/query")
async def query(data: QueryRequest):
    result = run_query(
        question=data.question,
        user_id=data.user_id
    )

    return result
