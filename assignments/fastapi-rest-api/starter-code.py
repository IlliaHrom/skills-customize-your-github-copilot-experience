from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI(title="Mergington Book API")

books = [
    {"id": 1, "title": "The Hobbit", "author": "J.R.R. Tolkien", "year": 1937},
    {"id": 2, "title": "Charlotte's Web", "author": "E.B. White", "year": 1952},
    {"id": 3, "title": "The Giver", "author": "Lois Lowry", "year": 1993},
]


class BookCreate(BaseModel):
    # Add title, author, and year fields
    pass


@app.get("/")
async def root():
    # Return a JSON response that identifies the API
    pass


@app.get("/books")
async def get_books(title: str | None = None):
    # Return all books, optionally filtering by title
    pass


@app.get("/books/{book_id}")
async def get_book(book_id: int):
    # Find and return the book with this ID
    # Raise HTTPException for a missing book
    pass


@app.post("/books", status_code=status.HTTP_201_CREATED)
async def create_book(book: BookCreate):
    # Add the book to the collection and return it
    pass
