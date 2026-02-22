print("🔥🔥🔥 GENERATION SERVICE FILE LOADED")
from sqlalchemy.orm import Session
from models.book_page import BookPage
from models.book import Book
from models.child import Child
from services.image_service import generate_page_image


def generate_book(book_id: str, db: Session):
    print("🚀 GENERATE_BOOK FUNCTION ENTERED")
    # 🔹 Fetch book
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        print("❌ Book not found")
        return

    # 🔹 Ensure master image exists BEFORE generation
    if not book.master_character_image_url:
        print("❌ No master image uploaded")
        book.status = "failed"
        db.commit()
        return

    print("MASTER IMAGE PATH:", book.master_character_image_url)

    book.status = "generating"
    db.commit()

    # 🔹 Fetch pages
    pages = db.query(BookPage).filter(
        BookPage.book_id == book_id
    ).all()

    # 🔹 Reset pages
    for page in pages:
        page.status = "pending"
        page.image_url = None
    db.commit()

    # 🔹 Fetch child
    child = db.query(Child).filter(
        Child.id == book.child_id
    ).first()

    # 🔹 Generate images
    for page in pages:
        print("Processing letter:", page.letter)

        try:
            page.status = "generating"
            db.commit()

            image_url = generate_page_image(
                book.id,
                child.name,
                child.age,
                page.letter,
                book.master_character_image_url
            )

            print("Image created at:", image_url)

            page.image_url = image_url
            page.status = "completed"
            db.commit()

        except Exception as e:
            print("❌ ERROR:", repr(e))

            page.status = "failed"
            db.commit()

            book.status = "failed"
            db.commit()
            return

    # 🔹 Mark complete
    book.status = "completed"
    db.commit()
