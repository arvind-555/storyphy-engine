from pydantic import BaseModel
from uuid import UUID

# -------- CHILD --------

class ChildCreate(BaseModel):
    name: str
    age: int


class ChildResponse(BaseModel):
    id: UUID
    name: str
    age: int


    class Config:
        from_attributes = True


# -------- BOOK --------

class BookCreate(BaseModel):
    child_id: str
    theme: str


class BookResponse(BaseModel):
    id: UUID
    child_id: UUID
    theme: str
    status: str

    class Config:
        from_attributes = True
