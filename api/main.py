""" 
Idea is to use FastAPI, here is a tutorial:
1. API Authentication (from the .env file)
2. Get database list
3. Read (metadata, image_path) from a picked database
4. Write (metadata, image_path) to a picked database
5. Write image to a picked database

The API will handle the files for saving images (file_path in sqlite, actual image on disk)

"""
from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello, EcoSight!"}


if __name__ == "__main__":
  uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)