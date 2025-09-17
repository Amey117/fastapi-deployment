from fastapi import FastAPI
from pydantic import BaseModel,Field
from enum import IntEnum
from typing import List,Optional


class Priority(IntEnum):
    LOW = 3
    MEDIUM = 2
    HIGH = 1


class TodoBase(BaseModel):
    todo_name:str = Field(...,min_length=3,max_length=264)
    todo_desc:str = Field(...)
    priority:Priority = Field(default=Priority.LOW)
    

class TodoCreate(TodoBase):
    pass

class TodoUpdate(TodoBase):
    todo_name:Optional[str] = Field(None,min_length=3,max_length=264)
    todo_desc:Optional[str] = Field(None)
    priority:Optional[Priority] = Field(None)


class Todo(TodoBase):
    todo_id:int = Field(...,description='unique id for todo')



app = FastAPI()

@app.get("/")
def entry():
    print("first get request")
    return "done"

todos = [
    Todo(todo_id=1,todo_name="task1",todo_desc="task1 desc",priority=Priority.LOW),
    Todo(todo_id=2,todo_name="task2",todo_desc="task2 desc",priority=Priority.LOW),
    Todo(todo_id=3,todo_name="task3",todo_desc="task3 desc",priority=Priority.HIGH),
    Todo(todo_id=4,todo_name="task4",todo_desc="task4 desc",priority=Priority.LOW),
    Todo(todo_id=5,todo_name="task5",todo_desc="task5 desc",priority=Priority.MEDIUM)
]


@app.get("/todo/{todo_id}",response_model=Todo)
def get_todo(todo_id:int):
    result=None
    for todo in todos:
        if todo.todo_id==todo_id:
            result = todo
    return result


@app.get("/todos",response_model=List[Todo])
def get_todo(first_n:int=None):
    if first_n:
        return todos[:first_n+1]
    return  todos
    
@app.post("/todo",response_model=Todo)
def create_todo(ntodo:TodoCreate):
    new_todo = Todo(
        todo_id = max(todo.todo_id for todo in todos) + 1,
        todo_name=ntodo.todo_name,
        todo_desc=ntodo.todo_desc,
        priority = ntodo.priority
    )
    todos.append(new_todo)
    return new_todo

    