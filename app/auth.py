from fastapi import APIRouter, Depends, HTTPException
from app.db import db
from app.schemas import UserBase, UserResponse
from app.utils import hash_password, verify_password, create_access_token
from datetime import timedelta

router = APIRouter()
users_collection = db["users"]

# REGISTER
@router.post("/register", response_model=UserResponse)
def register(user: UserBase):
    if users_collection.find_one({"username": user.username}):
        raise HTTPException(status_code=400, detail="Username already registered")

    hashed_pw = hash_password(user.password)
    new_user = {"username": user.username, "password": hashed_pw}
    result = users_collection.insert_one(new_user)

    # ambil id dari MongoDB
    user_id = str(result.inserted_id)

    return {"id": user_id, "username": user.username}

# LOGIN
@router.post("/login")
def login(user: UserBase):
    db_user = users_collection.find_one({"username": user.username})
    if not db_user or not verify_password(user.password, db_user["password"]):
        raise HTTPException(status_code=400, detail="Invalid username or password")

    access_token_expires = timedelta(minutes=30)
    access_token = create_access_token(
        data={"sub": db_user["username"]}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}
