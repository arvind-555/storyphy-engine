from models.database import SessionLocal
from services.generation_service import generate_book

def run_book_generation(book_id: str):
    db = SessionLocal()
    try:
        generate_book(book_id, db)
    finally:
        db.close()
