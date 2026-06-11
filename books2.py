from fastapi import FastAPI, Body
from pydantic import BaseModel
app = FastAPI()

class Book:
    id: int
    title: str
    author: str
    isFinished: bool
    description: str
    rating: float

    def __init__(self, id, title, author, isFinished, description, rating):
        self.id = id
        self.title = title
        self.author = author
        self.isFinished = isFinished
        self.description = description
        self.rating = rating

class BookRequest(BaseModel):
    id: int
    title: str
    author: str
    isFinished: bool
    description: str
    rating: float

BOOKS=[
    Book(1,'Immortals of Meluha', 'Amish', True, 'A historic love tale', 4.5),
    Book(2, 'Silent Patient', 'Alex Michaelides', True, 'Beauty is the plot twist', 4),
    Book(3, 'Desandhiri', 'S Ramakrishnan', True, 'Travelling is an art', 4),
    Book(4, 'White nights', 'Fyodor Destoyevsky', True, 'Slow poison', 4.5),
    Book(5, 'Kite Runner', 'Khaled Husseini', True, 'A tale of Afghan', 4.5),
    Book(6, 'Never lie', 'Freida McFadden', True, 'Lost track of time', 4),

]
@app.get("/books")
async def read_all_books():
    return BOOKS

@app.post("/add_book")
async def add_book(book_request:BookRequest):
    new_book = Book(**book_request.model_dump())
    BOOKS.append(new_book)
    return new_book