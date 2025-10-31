from fastapi import APIRouter, Depends, HTTPException
from ..db import database, tables
from pydantic import BaseModel
from typing import List, Optional
import random, datetime

router = APIRouter()

class ExamCreate(BaseModel):
    title: str
    grade: str
    subject: str
    type: str
    year_predicted_for: Optional[int] = None
    total_score: Optional[float] = 10.0

@router.post("/generate")
async def generate_exams(payload: ExamCreate):
    """
    Generate 11 exam templates based on simple rule-based generator.
    """
    exams_out = []
    for i in range(11):
        title = f"{payload.title} - Dự đoán {i+1}"
        # simple distribution: mix of MCQ and written
        questions = []
        for qid in range(1, 11):  # 10 questions sample
            qtype = "MCQ" if qid <= 6 else "WRITTEN"
            score = round(payload.total_score * (0.1 if qtype=="MCQ" else 0.2), 2)
            q = {
                "id": qid,
                "text": f"Câu {qid}: Nội dung mẫu cho {payload.subject} (đề {i+1})",
                "type": qtype,
                "score": score,
                "difficulty": random.choice(["easy","medium","hard"]),
                "answer": "A" if qtype=="MCQ" else "Đáp án mẫu"
            }
            questions.append(q)
        exam_obj = {
            "title": title,
            "grade": payload.grade,
            "subject": payload.subject,
            "type": payload.type,
            "year_predicted_for": payload.year_predicted_for,
            "total_score": payload.total_score,
            "payload": {"questions": questions},
            "created_at": datetime.datetime.utcnow().isoformat()
        }
        ins = tables.exams.insert().values(
            title=exam_obj["title"],
            grade=exam_obj["grade"],
            subject=exam_obj["subject"],
            type=exam_obj["type"],
            year_predicted_for=exam_obj["year_predicted_for"],
            total_score=exam_obj["total_score"],
            payload=exam_obj["payload"],
            created_by=None
        )
        await database.execute(ins)
        exams_out.append(exam_obj)
    return {"created": len(exams_out), "exams": exams_out}

@router.get("/")
async def list_exams(subject: Optional[str] = None, grade: Optional[str] = None):
    query = tables.exams.select()
    if subject:
        query = query.where(tables.exams.c.subject == subject)
    if grade:
        query = query.where(tables.exams.c.grade == grade)
    rows = await database.fetch_all(query)
    return rows

@router.get("/{exam_id}")
async def get_exam(exam_id: int):
    row = await database.fetch_one(tables.exams.select().where(tables.exams.c.id == exam_id))
    if not row:
        raise HTTPException(status_code=404, detail="Exam not found")
    return row