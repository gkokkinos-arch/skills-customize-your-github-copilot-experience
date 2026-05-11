# 📘 Assignment: FastAPI + SQLite Persistent Todo API

## 🎯 Objective

Build a FastAPI Todo API that stores data in a SQLite database instead of memory. In this assignment, you will practice database modeling, persistent CRUD operations, and clean API error handling.

## 📝 Tasks

### 🛠️ Set Up FastAPI with SQLite

#### Description
Create a FastAPI application connected to a local SQLite database. Define a Todo model and initialize the database tables when the app starts.

#### Requirements
Completed program should:

- Configure a SQLite database connection
- Define a Todo data model with fields such as `id`, `title`, `completed`, and `priority`
- Create database tables automatically on startup
- Add a `GET /health` endpoint that returns `{ "status": "ok" }`

### 🛠️ Build Persistent CRUD Endpoints

#### Description
Implement API endpoints that create, read, update, and delete Todo items, with all data stored in SQLite.

#### Requirements
Completed program should:

- Add `POST /todos` to create a new todo
- Add `GET /todos` to return all todos
- Add `GET /todos/{todo_id}` to return one todo by id
- Add `PUT /todos/{todo_id}` to update title, completed status, or priority
- Add `DELETE /todos/{todo_id}` to remove a todo

### 🛠️ Validate Data and Handle Errors

#### Description
Use request models and validation rules to reject bad input and return clear API responses for missing resources.

#### Requirements
Completed program should:

- Reject empty titles and invalid priority values
- Return `404` when a requested todo does not exist
- Return helpful JSON validation errors for invalid requests
- Return consistent success/error response formats
