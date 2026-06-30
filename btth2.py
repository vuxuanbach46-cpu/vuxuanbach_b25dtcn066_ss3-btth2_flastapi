from fastapi import FastAPI

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2022,
        "is_available": True,
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Tran Van B",
        "category": "web",
        "year": 2021,
        "is_available": False,
    },
    {
        "id": 3,
        "title": "FastAPI Guide",
        "author": "Le Van C",
        "category": "programming",
        "year": 2023,
        "is_available": False,
    },
]


@app.get("/books/available")
def books_availabale() :
  list_available = []
  for value in books :
    if value['is_available'] == True :
      list_available.append(value)
      
  return list_available


@app.get("/books/borrowed")
def books_borrow():
  return [value for value in books if value['is_available'] == False]




