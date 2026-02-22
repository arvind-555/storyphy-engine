from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
import uuid
from models.base import Base

class Book(Base):
    __tablename__ = "books"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    child_id = Column(UUID(as_uuid=True), ForeignKey("children.id"))
    theme = Column(String)
    status = Column(String, default="pending")

    child_photo_url = Column(String, nullable=True)
    master_character_image_url = Column(String, nullable=True)

    cover_image_url = Column(String, nullable=True)
    pdf_url = Column(String, nullable=True)   # 🔥 THIS LINE
