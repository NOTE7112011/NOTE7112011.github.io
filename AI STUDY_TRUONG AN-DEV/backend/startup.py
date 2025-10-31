import asyncio
from .db.database import database
from .initial_data import create_tables

async def startup():
    await database.connect()
    create_tables()

async def shutdown():
    await database.disconnect()