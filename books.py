from fastapi import FastAPI
from fastapi.params import Body

app = FastAPI()

BOOKS = [
    {"title": "book1","author": "author1", "subject":"subject1" },
    {"title": "My second book","author": "author2", "subject":"subject1" },
    {"title": "My third book","author": "author3", "subject":"subject2" },
    {"title": "My fourth book","author": "author4","subject":"subject3" },
    {"title": "My fifth book","author": "author5", "subject":"subject3" },
    {"title": "My sixth book","author": "author1", "subject":"subject1" },
]
@app.get("/books")
async def read_all_books():
    return BOOKS


@app.get("/books/{book_title}")
async def read_book(book_title:str):
    for book in BOOKS:
        if book.get("title").casefold() == book_title.casefold():
            return book


@app.get("/books/")
async def read_subject_by_query(book_subject:str):
    book_to_return = []
    for book in BOOKS:
        if book.get("subject").casefold() == book_subject.casefold():
            book_to_return.append(book)
    return book_to_return
@app.get("/books/byauthor/")
async def read_books_author_by_query(book_author:str):
    books_to_return = []
    for book in BOOKS:
        if book.get("author").casefold() == book_author.casefold():
            books_to_return.append(book)
    return books_to_return

@app.get("/books/{book_author}/")
async def read_author_subject_by_query(book_author:str, subject:str):
    book_to_return = []
    for book in BOOKS:
        if book.get("author").casefold() == book_author.casefold() and book.get("subject").casefold() == subject.casefold():
            book_to_return.append(book)

    return book_to_return


@app.post("/books/add_book")
async def add_book(new_book= Body()):
    BOOKS.append(new_book)

@app.put("/books/update_book")
async def update_book(update_book=Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i].get("title").casefold() == update_book.get("title").casefold():
            BOOKS[i]=update_book

@app.delete("/books/delete_book")
async def delete_book(book_title:str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get("title").casefold() == book_title.casefold():
            BOOKS.pop(i)
            break

