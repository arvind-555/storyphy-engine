from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
import uuid
from models.base import Base

class BookPage(Base):
    __tablename__ = "book_pages"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    book_id = Column(UUID(as_uuid=True), ForeignKey("books.id"), nullable=False)

    letter = Column(String, nullable=False)
    page_number = Column(Integer, nullable=False)

    title = Column(String, nullable=True)
    text_content = Column(String, nullable=True)
    image_url = Column(String, nullable=True)

    status = Column(String, default="pending")
