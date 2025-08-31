from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

#Define a model for Book
class Book(BaseModel):
    title: str
    price: float

#temporary memory storage
books_db=[]

@app.get("/")
async def first_api():
    return {"message":"Hello World"}

@app.post("/books/create")
async def create_book(book: Book):
    books_db.append(book)
    return {"message":"Book added successfully", "book": book}

@app.get("/books")
async def get_books():
    return books_db