Log Analyzer API (FastAPI)

A simple Log Analyzer API built using FastAPI that helps analyze log entries based on log levels such as INFO, WARNING, and ERROR.
This project demonstrates clean backend architecture, separation of concerns, and API best practices.

Key Features

REST API built using FastAPI

Separate layers:

Router → Handles HTTP requests

Service → Contains business logic

Query parameter–based log filtering

Clean and scalable response format

Auto-generated Swagger documentation


Technologies Used

Python

FastAPI

Uvicorn

REST API concepts


# 📌 What I Learned – FastAPI Log Analyzer API

This project helped me understand how to build a **basic backend API using FastAPI** with proper structure and separation of concerns.

---

## 🚀 Project Overview

I created a simple **Log Analyzer API** where:

* A client sends a **GET request** with a log level (`info`, `error`, or `warning`)
* The API returns logs related to that level in JSON format

Example:

```
GET /logs?level=error
```

---

## 🧠 Key Concepts I Learned

### 1️⃣ FastAPI Project Structure

I learned that a FastAPI project should be structured into separate parts:

* **main.py** → starts the server using Uvicorn
* **router (API layer)** → handles HTTP requests
* **service layer** → contains only business logic

This separation makes the code cleaner and easier to maintain.

---

### 2️⃣ Role of APIRouter

* `APIRouter` is used to define and organize API endpoints
* It helps keep `main.py` clean
* Each router handles a specific set of routes

---

### 3️⃣ Handling Query Parameters

I learned how to:

* Accept query parameters using `Query`
* Make parameters required
* Add descriptions for API documentation

Example:

```
/logs?level=info
```

---

### 4️⃣ Service Layer (Business Logic)

I understood that:

* The **router should NOT contain logic**
* All processing logic should be inside a **service class**

In this project:

* The service receives the log level
* Validates it
* Returns logs or an error message

---

### 5️⃣ Logic Flow of the API

The request flow works like this:

Client → Router → Service → Response (JSON)

This helped me understand how backend APIs work internally.

---

### 6️⃣ Defensive Coding

I learned to prevent errors by:

* Converting input to lowercase using `level.lower()`
* Handling invalid input gracefully

This makes the API more user-friendly and stable.

---

## 🌱 Key Takeaway

> **Router handles HTTP requests, service handles logic, and FastAPI returns JSON responses.**

This project improved my confidence in backend development and helped me understand how to think step-by-step instead of memorizing code.

---

## 🔮 Next Improvements

* Read logs from a file instead of hardcoded data
* Add response models using Pydantic
* Add error handling and logging

---

✨ This project was an important step in my backend and DevOps learning journey.

