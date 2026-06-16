from pydantic import BaseModel
from typing import Optional


class BookBase(BaseModel):
    title: str
    author: str
    description: Optional[str] = ""
    publisher: Optional[str] = ""
    year: Optional[int] = None
    category: Optional[str] = "12+"
    status: Optional[str] = "available"
    favorite: Optional[bool] = False
    reserved: Optional[bool] = False
    cover_url: Optional[str] = ""


class BookCreate(BookBase):
    pass


class BookUpdate(BookBase):
    pass


class Book(BookBase):
    id: int
    added_at: str