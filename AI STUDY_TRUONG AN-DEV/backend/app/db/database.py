from sqlalchemy import create_engine, MetaData
from databases import Database
from ..core.config import settings
DATABASE_URL = settings.DATABASE_URL

database = Database(DATABASE_URL)
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {})
metadata = MetaData()