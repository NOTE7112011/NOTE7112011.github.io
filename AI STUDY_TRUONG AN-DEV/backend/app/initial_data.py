"""
Seed script to create DB tables.
"""
from .db import database, engine, metadata
def create_tables():
    metadata.create_all(engine)
if __name__ == "__main__":
    create_tables()
    print("Created tables")