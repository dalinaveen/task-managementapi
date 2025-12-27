from pydantic import BaseModel
from datetime import datetime

# Task Schemas
class TaskBase(BaseModel):
    title: str
    description: str | None = None
    completed: bool | None = False

class TaskCreate(TaskBase):
    pass

class TaskUpdate(TaskBase):
    pass

class TaskResponse(TaskBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True

# User Schemas
class UserCreate(BaseModel):
    username: str
    password: str
    role: str | None = "user"

class UserResponse(BaseModel):
    id: int
    username: str
    role: str

    class Config:
        orm_mode = True

# Token Schemas
class Token(BaseModel):
    access_token: str
    token_type: str
