from fastapi import FastAPI, Depends, HTTPException, Query
from typing import List, Optional
from .database import get_db, Base, engine
from .models import Todo
from .schemas import TodoCreate, TodoUpdate, TodoResponse
from .crud import get_todos, get_todo, create_todo, update_todo, delete_todo

# Создание таблиц
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Todo API",
    description="Простое API для управления задачами (CRUD) с фильтрацией и документацией.",
    version="1.0.0"
)

@app.get("/todos", response_model=List[TodoResponse], tags=["todos"],
         summary="Список задач",
         description="Получить список всех задач с возможностью фильтрации по статусу и заголовку.")
def list_todos(
    completed: Optional[bool] = Query(None, description="Фильтр по статусу выполнения"),
    title: Optional[str] = Query(None, description="Поиск по части заголовка (регистронезависимо)"),
    db = Depends(get_db)
):
    return get_todos(db, completed, title)

@app.get("/todos/{todo_id}", response_model=TodoResponse, tags=["todos"],
         summary="Получить задачу",
         description="Получить одну задачу по ID.")
def read_todo(todo_id: int, db = Depends(get_db)):
    todo = get_todo(db, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return todo

@app.post("/todos", response_model=TodoResponse, status_code=201, tags=["todos"],
          summary="Создать задачу",
          description="Создать новую задачу.")
def create_new_todo(todo: TodoCreate, db = Depends(get_db)):
    return create_todo(db, todo)

@app.put("/todos/{todo_id}", response_model=TodoResponse, tags=["todos"],
         summary="Обновить задачу",
         description="Обновить данные существующей задачи.")
def update_existing_todo(todo_id: int, todo_update: TodoUpdate, db = Depends(get_db)):
    todo = update_todo(db, todo_id, todo_update)
    if not todo:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return todo

@app.delete("/todos/{todo_id}", status_code=204, tags=["todos"],
            summary="Удалить задачу",
            description="Удалить задачу по ID.")
def remove_todo(todo_id: int, db = Depends(get_db)):
    todo = delete_todo(db, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return None