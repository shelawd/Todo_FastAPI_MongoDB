from fastapi import FastAPI
from app.todo import todo_router
from app.auth import router as auth_router

app = FastAPI(title="Todo API with FastAPI & MongoDB")

# Routes
app.include_router(auth_router, prefix="/auth", tags=["Auth"])
app.include_router(todo_router, prefix="/todos", tags=["Todos"])
