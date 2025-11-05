from pydantic import BaseModel, Field
from typing import Optional

class TodoBase(BaseModel):
    title: str = Field(..., example="Buy groceries")
    description: Optional[str] = Field(None, example="Milk, eggs, bread")
    completed: bool = Field(False, example=False)

class TodoCreate(TodoBase):
    pass

class TodoUpdate(BaseModel):
    title: Optional[str] = Field(None, example="Updated title")
    description: Optional[str] = Field(None, example="Updated description")
    completed: Optional[bool] = Field(None, example=True)

class TodoResponse(TodoBase):
    id: int

    class Config:
        from_attributes = True  # Важно для Pydantic v2