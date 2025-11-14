
from fastapi import APIRouter

router = APIRouter(prefix="/webhooks", tags=["Webhooks"])

@router.get("/")
def list_webhooks():
    return []
