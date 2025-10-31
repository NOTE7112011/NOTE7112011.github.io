from sqlalchemy import Table, Column, Integer, String, Boolean, Text, DateTime, ForeignKey, JSON, Float
from .database import metadata
import datetime

users = Table(
    "users",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("email", String, unique=True, index=True, nullable=False),
    Column("name", String),
    Column("role", String, default="student"),  # admin/teacher/student
    Column("created_at", DateTime, default=datetime.datetime.utcnow),
)

exams = Table(
    "exams",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("title", String, nullable=False),
    Column("grade", String),
    Column("subject", String),
    Column("type", String),
    Column("year_predicted_for", Integer, nullable=True),
    Column("total_score", Float, default=10.0),
    Column("payload", JSON),  # questions + metadata
    Column("created_by", Integer, ForeignKey("users.id")),
    Column("created_at", DateTime, default=datetime.datetime.utcnow),
)

submissions = Table(
    "submissions",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("user_id", Integer, ForeignKey("users.id")),
    Column("exam_id", Integer, ForeignKey("exams.id")),
    Column("answers", JSON),
    Column("auto_score", Float, default=0.0),
    Column("feedback", JSON),
    Column("created_at", DateTime, default=datetime.datetime.utcnow),
)

matches = Table(
    "matches",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("title", String),
    Column("participants", JSON),
    Column("exam_id", Integer, ForeignKey("exams.id")),
    Column("created_at", DateTime, default=datetime.datetime.utcnow),
)