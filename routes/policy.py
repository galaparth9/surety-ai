from fastapi import APIRouter
from app.repositories.policy_repo import get_user_policies

router = APIRouter()


@router.get("/policies/{user_id}")
def get_policies(user_id: str):
    return get_user_policies(user_id)
