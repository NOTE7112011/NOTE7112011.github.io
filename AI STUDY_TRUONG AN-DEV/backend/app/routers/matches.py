from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from ..db import tables, database
import datetime

router = APIRouter()

class MatchCreate(BaseModel):
    title: str
    participants: list
    exam_id: int

@router.post("/create")
async def create_match(payload: MatchCreate):
    ins = tables.matches.insert().values(
        title=payload.title,
        participants=payload.participants,
        exam_id=payload.exam_id
    )
    await database.execute(ins)
    return {"status": "ok", "title": payload.title}