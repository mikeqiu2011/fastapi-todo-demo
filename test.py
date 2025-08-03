from enum import IntEnum
from typing import Optional
import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

api = FastAPI()

class Priority(IntEnum):
    LOW = 3
    MEDIUM = 2
    HIGH = 1

class TodoBase(BaseModel):
    title: str = Field(min_length=3, max_length=100, description="The title of the todo")
    description: str = Field(min_length=3, max_length=100, description="The description of the todo")
    priority: Priority = Field(default=Priority.LOW, description="The priority of the todo")

class TodoCreate(TodoBase):
    pass

class Todo(TodoBase):
    todo_id: int = Field(description="The id of the todo")

class TodoUpdate(TodoBase):
    title: Optional[str] = Field(min_length=3, max_length=100, description="The title of the todo")
    description: Optional[str] = Field(min_length=3, max_length=100, description="The description of the todo")
    priority: Optional[Priority] = Field(default=Priority.LOW, description="The priority of the todo")




all_todos = [
    Todo(todo_id=1, title="sports", description="go to the gym", priority=Priority.HIGH),
    Todo(todo_id=2, title="study", description="study python", priority=Priority.MEDIUM),
    Todo(todo_id=3, title="read", description="read a book", priority=Priority.LOW),
    Todo(todo_id=4, title="sleep", description="sleep 8 hours", priority=Priority.LOW),
    Todo(todo_id=5, title="eat", description="eat healthy", priority=Priority.HIGH),

]



# query parameters
@api.get("/todos", response_model=list[Todo])
def get_todos(first_n: int = None):
    if first_n is None:
        return all_todos
    return all_todos[:first_n]

# path parameters
@api.get("/todos/{todo_id}", response_model=Todo)
def get_todo(todo_id: int):
    todo = next((todo for todo in all_todos if todo.todo_id == todo_id), None)
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

# post method
@api.post("/todos", response_model=Todo)
def create_todo(todo: TodoCreate):
    new_todo_id = max(t.todo_id for t in all_todos) + 1 if all_todos else 1
    new_todo = Todo(
        todo_id=new_todo_id,
        title=todo.title,
        description=todo.description,
        priority=todo.priority
    )
    all_todos.append(new_todo)
    return new_todo


# put method
@api.put("/todos/{todo_id}", response_model=Todo)
def update_todo(todo_id: int, todo: TodoUpdate):
    # Find the todo to update
    todo_to_update = next((t for t in all_todos if t.todo_id == todo_id), None)
    if todo_to_update is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    update_data = todo.model_dump()
    # Only update fields that are not None, otherwise keep original value
    for field, value in update_data.items():
        if value is not None:
            setattr(todo_to_update, field, value)
    return todo_to_update

if __name__ == "__main__":
    uvicorn.run(api, host="0.0.0.0", port=8000)
