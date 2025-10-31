from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import auth, exams, ocr, ai, matches, admin
import os

app = FastAPI(title="EduExam AI - Phase1")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# include routers
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(exams.router, prefix="/exams", tags=["exams"])
app.include_router(ocr.router, prefix="/ocr", tags=["ocr"])
app.include_router(ai.router, prefix="/ai", tags=["ai"])
app.include_router(matches.router, prefix="/matches", tags=["matches"])
app.include_router(admin.router, prefix="/admin", tags=["admin"])

@app.get("/")
def root():
    return {"message": "EduExam AI backend running"}