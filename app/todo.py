from fastapi import APIRouter, HTTPException
from app.db import todo_collection
from app.schemas import TodoBase, TodoResponse
from app.utils import todo_helper
from bson import ObjectId

todo_router = APIRouter()

# Create Todo
@todo_router.post("/todos/", response_model=TodoResponse)
def create_todo(todo: TodoBase):
    new_todo = todo_collection.insert_one(todo.dict())
    created_todo = todo_collection.find_one({"_id": new_todo.inserted_id})
    return todo_helper(created_todo)

# Get All Todos
@todo_router.get("/todos", response_model=list[TodoResponse])
def get_all_todos():
    todos = [todo_helper(todo) for todo in todo_collection.find()]
    return todos

# Get Todo by ID
@todo_router.get("/todos/{id}", response_model=TodoResponse)
def get_todo(id: str):
    todo = todo_collection.find_one({"_id": ObjectId(id)})
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo_helper(todo)

#Update Todo by ID
@todo_router.put("/todos/{id}", response_model=TodoResponse)
def update_todo(id: str, todo: TodoBase):
    updated_todo = todo_collection.find_one_and_update(
        {"_id": ObjectId(id)},
        {"$set": todo.dict()},
        return_document=True  # supaya return data yang sudah diupdate
    )
    if not updated_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo_helper(updated_todo)

# Delete Todo by ID
@todo_router.delete("/todos/{id}")
def delete_todo(id: str):
    delete_result = todo_collection.delete_one({"_id": ObjectId(id)})
    if delete_result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Todo not found")
    return {"message": "Todo deleted successfully"}