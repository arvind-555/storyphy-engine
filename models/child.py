from sqlalchemy import Column, String, Integer
from sqlalchemy.dialects.postgresql import UUID
from models.base import Base
import uuid

class Child(Base):
    __tablename__ = "children"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    photo_url = Column(String, nullable=True)
