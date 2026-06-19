# Backend Engineering Assignment

## Overview

This project demonstrates the design and implementation of a scalable backend system capable of ingesting large datasets from multiple APIs, storing them in PostgreSQL, and exposing analytical endpoints with optimized query performance.

Dataset Size:

* Customers: 100,000
* Orders: 1,000,000
* Refunds: 200,000

Technology Stack:

* Python
* FastAPI
* PostgreSQL
* SQLAlchemy
* Pandas
* Faker
* Locust

---

## Architecture

                    ┌──────────────────┐
                    │ Data Generator   │
                    │ Faker + Seed 42  │
                    └─────────┬────────┘
                              │
                              ▼
                   ┌────────────────────┐
                   │ CSV Datasets       │
                   │ 100K Customers     │
                   │ 1M Orders          │
                   │ 200K Refunds       │
                   └─────────┬──────────┘
                             │
                             ▼
                   ┌────────────────────┐
                   │ Mock APIs          │
                   │ FastAPI            │
                   └─────────┬──────────┘
                             │
                             ▼
                   ┌────────────────────┐
                   │ Ingestion Service  │
                   │ Pagination         │
                   │ Bulk Inserts       │
                   └─────────┬──────────┘
                             │
                             ▼
                   ┌────────────────────┐
                   │ PostgreSQL         │
                   │ 1.3M Records       │
                   └─────────┬──────────┘
                             │
                             ▼
                   ┌────────────────────┐
                   │ Analytics APIs     │
                   │ Summary            │
                   │ Revenue Trends     │
                   │ Top Customers      │
                   └────────────────────┘

Data Generation
→ Mock APIs
→ Ingestion Service
→ PostgreSQL
→ Analytics APIs

---

## Features

### Data Generation

Generated reproducible datasets using a fixed random seed.

* 100,000 Customers
* 1,000,000 Orders
* 200,000 Refunds

Chunked generation was implemented to minimize memory consumption.

### Mock APIs

Endpoints:

* GET /mock/customers
* GET /mock/orders
* GET /mock/refunds

Features:

* Pagination
* Configurable page size
* Consistent API response format

### Ingestion Service

Features:

* Pulls data from paginated APIs
* Bulk inserts into PostgreSQL
* Idempotent ingestion using ON CONFLICT DO NOTHING
* Handles large datasets efficiently

### Analytics APIs

GET /analytics/summary

Returns:

* Total Orders
* Total Revenue
* Total Refunds
* Net Revenue
* Average Order Value
* Repeat Customer Revenue

GET /analytics/revenue-trends

Monthly revenue aggregation.

GET /analytics/top-customers

Top customers ranked by spending.

---

## API Documentation

The project uses FastAPI and provides automatically generated API documentation.

Swagger UI:
http://localhost:8050/docs

ReDoc:
http://localhost:8050/redoc

Available Endpoints:

### Mock APIs

* GET /mock/customers
* GET /mock/orders
* GET /mock/refunds

### Analytics APIs

* GET /analytics/summary
* GET /analytics/revenue-trends
* GET /analytics/top-customers


## Performance Optimizations

* Bulk insert operations
* Pagination-based ingestion
* PostgreSQL indexing
* Optimized aggregation queries
* Idempotent ingestion
* Response-time monitoring middleware

---

## Load Testing

Tool Used:

* Locust

Configuration:

* Users: 20
* Spawn Rate: 2 users/sec

Results:

| Endpoint       | Average Response Time |
| -------------- | --------------------- |
| Summary        | 1543 ms               |
| Revenue Trends | 370 ms                |
| Top Customers  | 1452 ms               |

Failure Rate:

0%

---

## Setup Instructions

### Clone Repository

git clone <repository-url>

cd Scalable-Data-Ingestion-Analytics-Platform

### Create Virtual Environment

python -m venv env

env\Scripts\activate

### Install Dependencies

pip install -r requirements.txt

### Configure Environment Variables

Create .env file:

DATABASE_URL=postgresql+psycopg2://postgres:password@localhost:5432/backend_assignment

### Generate Data

python app/generators/generate_customers.py

python app/generators/generate_orders.py

python app/generators/generate_refunds.py

### Create Tables

python create_tables.py

### Start FastAPI

uvicorn app.main:app --reload --port 8050

### Run Ingestion

python -m app.ingestion.ingest

### Access API Documentation

http://127.0.0.1:8050/docs

### Run Load Test

locust -f load_test.py --host=http://127.0.0.1:8050


## Future Improvements

* Redis caching
* Materialized Views
* Celery background jobs
* Docker deployment
* Horizontal scaling

---

## Author

Dayanand
