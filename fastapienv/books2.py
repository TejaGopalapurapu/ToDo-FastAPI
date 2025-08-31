from fastapi import FastAPI, Body, Depends
from pydantic import BaseModel
from database import get_db, engine, Base
from models import BookDB
from sqlalchemy.orm import Session

Base.metadata.create_all(bind=engine)

app=FastAPI()

#Model for a book
#BaseModel is a data validation and settings management using python type annotations
class BookCreate(BaseModel):
#    id:int
    title:str
    price:float
    #optional:str=None
    Author:str=None

BOOKS=[]
#get all books
@app.get("/books")
async def read_all (db: Session = Depends(get_db)):
    return db.query(BookDB).all()

#create a book
# @app.post("/create")
# async def create_book(book: Book):
#     BOOKS.append(book)
#     return {"message":"Book added successfully", "book": book}
@app.post("/create")
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    db_book = BookDB(title=book.title, price=book.price, Author=book.Author)
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return {"message": "Book added successfully", "book": db_book}

#read a book by id
# @app.get("/books/{book_id}")
# async def read_book(book_id: int):
#    for book in BOOKS:
#          if book.id == book_id:
#               return book
#          return {"message":"Book not found"}  
@app.get("/books/{book_id}")
def read_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(BookDB).filter(BookDB.id == book_id).first()
    if book:
        return book
    return {"message": "Book not found"}


#update a book by id
# @app.put("books/{book_id}")
# async def update_book(book_id:int, updated_book:Book):
#     for book in BOOKS:
#         if book.id==book_id:
#             book.title=updated_book.title
#             book.price=updated_book.price
#             book.Author=updated_book.Author
#             return {"message":"Book updated successfully", "book": book}
#     return {"message":"Book not found"}
@app.put("/books/{book_id}")
def update_book(book_id: int, updated_book: BookCreate, db: Session = Depends(get_db)):
    book = db.query(BookDB).filter(BookDB.id == book_id).first()
    if book:
        book.title = updated_book.title
        book.price = updated_book.price
        book.Author = updated_book.Author
        db.commit()
        db.refresh(book)
        return {"message": "Book updated successfully", "book": book}
    return {"message": "Book not found"}


#delete a book by id
# @app.delete("/books/{book_id}")
# async def delete_book(book_id:int):
#     for book in BOOKS:
#         if book.id==book_id:
#             BOOKS.remove(book)
#             return {"message":"Book deleted successfully"}
#     return {"message":"Book not found"}
@app.delete("/books/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(BookDB).filter(BookDB.id == book_id).first()
    if book:
        db.delete(book)
        db.commit()
        return {"message": "Book deleted successfully"}
    return {"message": "Book not found"}
