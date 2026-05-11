# Starter Code for FastAPI + SQLite Persistent Todo API Assignment

from typing import Optional

from fastapi import FastAPI, HTTPException
from sqlmodel import Field, Session, SQLModel, create_engine, select

app = FastAPI()

sqlite_file_name = "todos.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"
engine = create_engine(sqlite_url, echo=False)


class TodoBase(SQLModel):
    title: str = Field(min_length=1)
    completed: bool = False
    priority: int = Field(default=3, ge=1, le=5)


class Todo(TodoBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)


class TodoCreate(TodoBase):
    pass


class TodoUpdate(SQLModel):
    title: Optional[str] = Field(default=None, min_length=1)
    completed: Optional[bool] = None
    priority: Optional[int] = Field(default=None, ge=1, le=5)


def create_db_and_tables() -> None:
    SQLModel.metadata.create_all(engine)


@app.on_event("startup")
def on_startup() -> None:
    create_db_and_tables()


@app.get("/health")
def health_check() -> dict:
    return {"status": "ok"}


# TODO: Implement POST /todos
# - Accept a TodoCreate model
# - Save it to the database
# - Return the created todo

# TODO: Implement GET /todos
# - Query all todos from SQLite
# - Return a list of Todo records

# TODO: Implement GET /todos/{todo_id}
# - Fetch one todo by id
# - Raise HTTPException(status_code=404, detail="Todo not found") if missing

# TODO: Implement PUT /todos/{todo_id}
# - Apply only provided fields from TodoUpdate
# - Save and return the updated todo

# TODO: Implement DELETE /todos/{todo_id}
# - Delete by id
# - Return a success message
