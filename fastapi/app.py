from fastapi import FastAPI, Form, File, UploadFile, Depends, HTTPException, status
from pydantic import BaseModel, Field, EmailStr
import asyncio
from typing import Optional
from fastapi.responses import JSONResponse
import shutil
import os

app = FastAPI()

class User(BaseModel):
    username: str
    email: str

async def save_user_to_db(user: User):
    await asyncio.sleep(3)  # Simulate delay
    print(f"Saved user: {user.username}")

@app.post("/register/")
async def register_user(user: User):
    await save_user_to_db(user)
    return {"message": f"User {user.username} registered successfully!"}

# Updated FastAPI Example
class Item(BaseModel):
    name: str
    price: float
    is_offer: Optional[bool] = None

@app.get("/items/{item_id}")
def read_item(item_id: int, q: Optional[str] = None):
    return {"item_id": item_id, "query": q}

@app.post("/items/")
def create_item(item: Item):
    return {"item_name": item.name, "price": item.price, "is_offer": item.is_offer}

@app.post("/login/")
def login(username: str = Form(...), password: str = Form(...)):
    return {"username": username, "password": password}

@app.post("/upload/")
def upload_file(file: UploadFile = File(...)):
    return {"filename": file.filename}


# Define model with validation
class User(BaseModel):
    username: str = Field(..., min_length=3, max_length=20)
    email: EmailStr
    age: Optional[int] = Field(None, gt=0, lt=120)
    is_active: bool = True

@app.post("/users/")
async def create_user(user: User):
    return {"message": "User created successfully!", "data": user}


def get_current_user(token: str = ""):
    if token != "secret-token":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing token",
        )
    return "chandru"  # simulate user

def common_filters(q: Optional[str] = None, limit: int = 10):
    return {"q": q, "limit": limit}

@app.get("/dashboard/")
def read_dashboard(
    user: str = Depends(get_current_user),
    filters: dict = Depends(common_filters)
):
    return {
        "message": f"Hello {user}, welcome to your dashboard!",
        "filters_applied": filters
    }


# Handling Forms, Files, and Uploads in FastAPI

UPLOAD_FOLDER = "uploaded_files"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)  

@app.post("/upload/")
async def upload_file(file: UploadFile = File(...)):
    file_location = f"{UPLOAD_FOLDER}/{file.filename}"
    with open(file_location, "wb") as f:
        shutil.copyfileobj(file.file, f)
    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "saved_to": file_location
    }

@app.post("/submit-form/")
async def submit_form(
    username: str = Form(...),
    email: str = Form(...),
    file: UploadFile = File(...)
):
    file_location = f"{UPLOAD_FOLDER}/{file.filename}"
    with open(file_location, "wb") as f:
        shutil.copyfileobj(file.file, f)

    return {
        "username": username,
        "email": email,
        "uploaded_file": file.filename,
        "saved_to": file_location
    }
