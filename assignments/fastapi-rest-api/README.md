# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a REST API using FastAPI and practice creating endpoints, request validation, and response handling. By the end, you will implement a small API that supports creating, reading, updating, and deleting items.

## 📝 Tasks

### 🛠️ Set Up a Basic FastAPI App

#### Description
Create a FastAPI application with a root endpoint and a health-check endpoint to confirm your server is running.

#### Requirements
Completed program should:

- Create an app instance using `FastAPI()`
- Add a `GET /` endpoint that returns a welcome JSON message
- Add a `GET /health` endpoint that returns `{ "status": "ok" }`
- Run successfully with Uvicorn

### 🛠️ Implement Item Endpoints (CRUD)

#### Description
Add endpoints to manage a simple in-memory list of items. Each item should include at least an `id`, `name`, and `price`.

#### Requirements
Completed program should:

- Add `POST /items` to create a new item
- Add `GET /items` to return all items
- Add `GET /items/{item_id}` to return one item by id
- Add `PUT /items/{item_id}` to update an existing item
- Add `DELETE /items/{item_id}` to remove an item

### 🛠️ Add Validation and Error Handling

#### Description
Use Pydantic models to validate input data and return helpful errors when requests are invalid or items do not exist.

#### Requirements
Completed program should:

- Define request/response models with Pydantic
- Reject invalid data such as empty names or negative prices
- Return a `404` error when an item id does not exist
- Return clear JSON error messages for invalid requests
