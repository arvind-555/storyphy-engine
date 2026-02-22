print("🚀 MAIN FILE LOADED")
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from fastapi import BackgroundTasks
from services.task_runner import run_book_generation
from models.book import Book
from models.base import Base
from models.database import engine
from models.child import Child
from models.dependencies import get_db
from models.book_page import BookPage
from services.pdf_service import generate_pdf
import string
from services.generation_service import generate_book
from models.schemas import (
    ChildCreate,
    ChildResponse,
    BookCreate,
    BookResponse
)
import models
app = FastAPI()
Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "Storyphy Engine Running"}


@app.post("/children", response_model=ChildResponse)
def create_child(child: ChildCreate, db: Session = Depends(get_db)):
    new_child = Child(
        name=child.name,
        age=child.age
    )
    db.add(new_child)
    db.commit()
    db.refresh(new_child)


    return new_child

@app.post("/books", response_model=BookResponse)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    new_book = Book(
        child_id=book.child_id,
        theme=book.theme
    )
    db.add(new_book)
    db.commit()
    db.refresh(new_book)

    # Create A-Z page skeleton
    for index, letter in enumerate(string.ascii_uppercase):
        page = BookPage(
            book_id=new_book.id,
            letter=letter,
            page_number=index + 1,
            status="pending"
        )
        db.add(page)

    db.commit()

    return new_book

from fastapi import UploadFile, File
import os
import shutil

UPLOAD_DIR = "generated_images"

@app.post("/books/{book_id}/upload-photo")
def upload_child_photo(
    book_id: str,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        return {"error": "Book not found"}

    book_folder = os.path.join(UPLOAD_DIR, book_id)
    os.makedirs(book_folder, exist_ok=True)

    original_path = os.path.join(book_folder, "original_photo.png")

    with open(original_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Create master placeholder
    master_path = os.path.join(book_folder, "master_character.png")
    shutil.copy(original_path, master_path)

    # Update DB
    book.child_photo_url = original_path
    book.master_character_image_url = master_path
    db.commit()

    return {"message": "Photo uploaded successfully"}

@app.post("/books/{book_id}/generate-pdf")
def create_pdf(book_id: str, db: Session = Depends(get_db)):
    pdf_path = generate_pdf(book_id, db)
    return {"pdf_path": pdf_path}

@app.post("/books/{book_id}/generate")
def trigger_generation(book_id: str, db: Session = Depends(get_db)):
    print("🔥 GENERATE ENDPOINT HIT")
    generate_book(book_id, db)
    return {"message": "Generation started"}

@app.get("/books/{book_id}/status")
def get_book_status(book_id: str, db: Session = Depends(get_db)):

    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        return {"error": "Book not found"}

    pages = db.query(BookPage).filter(
        BookPage.book_id == book_id
    ).all()

    total_pages = len(pages)
    completed_pages = len([p for p in pages if p.status == "completed"])
    failed_pages = len([p for p in pages if p.status == "failed"])

    return {
        "book_status": book.status,
        "total_pages": total_pages,
        "completed_pages": completed_pages,
        "failed_pages": failed_pages,
        "pdf_generated": True if book.pdf_url else False
    } 

for route in app.routes:
    print(route.path)