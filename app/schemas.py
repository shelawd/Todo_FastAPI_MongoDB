from pydantic import BaseModel, Field
from typing import Optional

#Schema for Todo
class TodoBase(BaseModel):
    title: str = Field(..., min_length=3, max_length=50)
    description: Optional[str] = Field(None, max_length=300)
    completed: bool = False

class TodoResponse(TodoBase):
    id: str


#Schemas Register & Login
class UserBase(BaseModel):
    username: str = Field(..., min_length=3, max_length=20)
    password: str = Field(..., min_length=6)    

class UserResponse(BaseModel):
    id: str
    username: str