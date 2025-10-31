from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import os
from ..core.config import settings
import openai

router = APIRouter()

class AISolveReq(BaseModel):
    question: str

@router.post("/solve")
async def solve(req: AISolveReq):
    # If OPENAI_API_KEY present use OpenAI, else return mock
    api_key = settings.OPENAI_API_KEY
    if api_key:
        openai.api_key = api_key
        prompt = f"Giải chi tiết câu hỏi sau (tiếng Việt):\n\n{req.question}\n\nTrả lời có bước giải và kết luận."
        try:
            resp = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[{"role":"user","content":prompt}],
                max_tokens=800
            )
            text = resp.choices[0].message.content
            return {"answer": text}
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    # fallback mock
    return {"answer": f"(MOCK) Giải thích mẫu cho: {req.question}"}