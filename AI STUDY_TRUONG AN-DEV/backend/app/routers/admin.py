from fastapi import APIRouter, HTTPException
from ..core.config import get_admin_emails, settings

router = APIRouter()

@router.get("/whoami")
async def whoami():
    return {"admins_whitelist": get_admin_emails(), "env": settings.ENV}