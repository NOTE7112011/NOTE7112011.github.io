from fastapi import APIRouter, Request, Depends, HTTPException
from fastapi.responses import RedirectResponse
from ..core import config
from ..db import database, tables
import httpx
from typing import Optional

router = APIRouter()

@router.get("/google/login")
async def google_login():
    client_id = config.settings.GOOGLE_CLIENT_ID
    redirect_uri = config.settings.GOOGLE_CALLBACK_URL
    scope = "openid email profile"
    url = f"https://accounts.google.com/o/oauth2/v2/auth?response_type=code&client_id={client_id}&scope={scope}&redirect_uri={redirect_uri}"
    return RedirectResponse(url)

@router.get("/google/callback")
async def google_callback(code: Optional[str] = None):
    """
    Skeleton Google OAuth callback: exchange code for tokens, get userinfo,
    then create user if not exist and return a simple session token (mock).
    For production use proper session or JWT.
    """
    if not code:
        raise HTTPException(status_code=400, detail="Missing code")
    token_url = "https://oauth2.googleapis.com/token"
    data = {
        "code": code,
        "client_id": config.settings.GOOGLE_CLIENT_ID,
        "client_secret": config.settings.GOOGLE_CLIENT_SECRET,
        "redirect_uri": config.settings.GOOGLE_CALLBACK_URL,
        "grant_type": "authorization_code"
    }
    async with httpx.AsyncClient() as client:
        r = await client.post(token_url, data=data)
        token_resp = r.json()
        id_token = token_resp.get("id_token")
        access_token = token_resp.get("access_token")
        if not access_token:
            raise HTTPException(status_code=400, detail="OAuth failed")
        # fetch userinfo
        userinfo = (await client.get("https://www.googleapis.com/oauth2/v2/userinfo", headers={"Authorization": f"Bearer {access_token}"})).json()
    email = userinfo.get("email")
    name = userinfo.get("name")
    if not email:
        raise HTTPException(status_code=400, detail="No email from Google")
    query = tables.users.select().where(tables.users.c.email == email)
    row = await database.fetch_one(query)
    if not row:
        role = "student"
        if email in config.get_admin_emails():
            role = "admin"
        # insert user
        ins = tables.users.insert().values(email=email, name=name, role=role)
        await database.execute(ins)
    # For MVP we return a simple redirect to frontend with token in query (not secure)
    return RedirectResponse(url=f"http://localhost:3000/auth/success?email={email}")
