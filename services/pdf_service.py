import os
from reportlab.platypus import SimpleDocTemplate, Image, Spacer, Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.pagesizes import A5
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet
from models.book_page import BookPage
from models.book import Book

OUTPUT_DIR = "generated_books"

def generate_pdf(book_id: str, db):

    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        return None

    pages = db.query(BookPage).filter(
        BookPage.book_id == book_id
    ).order_by(BookPage.page_number).all()

    book_folder = os.path.join(OUTPUT_DIR, book_id)
    os.makedirs(book_folder, exist_ok=True)

    pdf_path = os.path.join(book_folder, "alphabet_book.pdf")

    doc = SimpleDocTemplate(pdf_path, pagesize=A5)
    elements = []

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        name="TitleStyle",
        parent=styles["Heading1"],
        fontSize=28,
        textColor=colors.black,
        spaceAfter=20
    )

    for page in pages:
        # Letter Title
        elements.append(Paragraph(page.letter, title_style))
        elements.append(Spacer(1, 0.3 * inch))

        # Image
        if page.image_url and os.path.exists(page.image_url):
            img = Image(page.image_url, width=4*inch, height=4*inch)
            elements.append(img)

        elements.append(Spacer(1, 0.5 * inch))

    doc.build(elements)

    book.pdf_url = pdf_path
    db.commit()

    return pdf_path
