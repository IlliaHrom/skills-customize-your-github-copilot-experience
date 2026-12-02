# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Learn to build and test a REST API with FastAPI by creating routes that return data, accept parameters, and handle POST requests.

## 📝 Tasks

### 🛠️ Create a FastAPI Application

#### Description
Set up a FastAPI app and create an endpoint that confirms the API is running.

#### Requirements
Completed program should:

- Import and create a `FastAPI` application.
- Define a `GET /` endpoint.
- Return a JSON response that identifies the API.
- Run the app locally with Uvicorn.

### 🛠️ Return and Filter Book Data

#### Description
Create endpoints that return a collection of books and a single book selected by ID.

#### Requirements
Completed program should:

- Define a `GET /books` endpoint that returns a list of at least three books.
- Define a `GET /books/{book_id}` endpoint that returns the matching book.
- Return an HTTP 404 response when the requested book ID does not exist.
- Accept a query parameter that optionally filters books by title.

### 🛠️ Add New Books

#### Description
Use a Pydantic model and a POST endpoint to add books to the in-memory collection.

#### Requirements
Completed program should:

- Define a Pydantic model with `title`, `author`, and `year` fields.
- Define a `POST /books` endpoint that accepts the model.
- Add the new book to the collection with a generated integer ID.
- Return the created book and an HTTP 201 status code.
