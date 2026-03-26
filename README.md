# Backend Developer Technical Assessment

## Overview

This project implements a **data pipeline using Dockerized microservices**:

**Flow:**
Flask API → FastAPI Pipeline → PostgreSQL → API Response

---

## Architecture

* **Flask (Mock Server)**
  Serves customer data from a JSON file with pagination.

* **FastAPI (Pipeline Service)**
  Fetches data from Flask, processes it, and stores it in PostgreSQL.

* **PostgreSQL (Database)**
  Stores customer records with upsert logic.

---

## Project Structure

```
backend-assessment/
│
├── docker-compose.yml
├── README.md
│
├── mock-server/
│   ├── app.py
│   ├── data/customers.json
│   ├── Dockerfile
│   └── requirements.txt
│
└── pipeline-service/
    ├── main.py
    ├── database.py
    ├── Dockerfile
    ├── requirements.txt
    ├── models/
    │   └── customer.py
    └── services/
        └── ingestion.py
```

---

## Prerequisites

* Docker Desktop (running)
* Python 3.10+
* Git

---

## Setup Instructions

### Clone the repository

```bash
git clone https://github.com/deepbamdale/backend-assessment.git
cd backend-assessment
```

### Start all services

```bash
docker compose up --build
```

---

## API Endpoints

### Flask Mock Server (Port 5000)

| Endpoint              | Method | Description             |
| --------------------- | ------ | ----------------------- |
| `/api/customers`      | GET    | Get paginated customers |
| `/api/customers/{id}` | GET    | Get single customer     |
| `/api/health`         | GET    | Health check            |

---

### FastAPI Pipeline (Port 8000)

| Endpoint              | Method | Description                   |
| --------------------- | ------ | ----------------------------- |
| `/api/ingest`         | POST   | Fetch & store data from Flask |
| `/api/customers`      | GET    | Get paginated DB records      |
| `/api/customers/{id}` | GET    | Get single customer           |

---

## Sample Requests

### Ingest Data

```bash
curl -X POST http://localhost:8000/api/ingest
```

### Get Customers

```bash
curl http://localhost:8000/api/customers?page=1&limit=5
```

### Get Single Customer

```bash
curl http://localhost:8000/api/customers/C001
```

---

##  Key Features

* JSON-based mock data (20+ records)
*  Pagination support (Flask & FastAPI)
*  SQLAlchemy ORM integration
*  PostgreSQL storage
*  Upsert logic (insert/update)
*  Dockerized multi-service setup
*  Error handling & retry logic for DB connection

---

## Known Behavior

* FastAPI waits for PostgreSQL using retry logic during startup
* Docker `depends_on` ensures container order but not readiness

---

## Evaluation Criteria Covered

* ✔ Flask Mock Server (50 pts)
* ✔ FastAPI Ingestion (50 pts)
* ✔ Docker Compose Setup (20 pts)
* ✔ Documentation (10 pts)
* ✔ Code Quality (10 pts)

---

## Conclusion

This project demonstrates:

* Backend API development (Flask + FastAPI)
* Data ingestion pipelines
* Database integration
* Docker-based deployment


