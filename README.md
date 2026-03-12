# Retail ETL FastAPI Application

A robust FastAPI application integrating Extract, Transform, Load (ETL) processing on startup and exposing comprehensive RESTful APIs for a retail database. This application automates the ingestion of raw sales CSV data into a structurally normalized MySQL database and serves read/write operations seamlessly via interactive API endpoints.

## Features

- **Automated Database & Table Generation**: Upon startup, the service automatically ensures the target MySQL database exists and provisions the necessary relational tables (Users, Products, Orders, Order Items).
- **Automated ETL Pipeline**: Ingests `feb_2026_sales.csv`, drops duplicates, normalizes the data, and successfully pushes relational records directly to the MySQL database.
- **RESTful Endpoints**: Perform Create, Read, Update, and Delete (CRUD) operations on all primary models. All GET routes come fully equipped with comprehensive query-parameter filtering.
- **Reporting System**: A highly customizable `GET /reports/sales` endpoint that combines multiple SQL JOINs across all tables to dynamically generate and download a filtered `.csv` sales report.
- **Pydantic Validation**: All POST and PUT requests are rigorously validated against strict `Pydantic` schemas, fully segregating internal database models from external HTTP payloads.

## Technology Stack

- **Framework**: [FastAPI](https://fastapi.tiangolo.com/)
- **Server**: Uvicorn
- **Database Server**: MySQL
- **ORM**: [SQLAlchemy](https://www.sqlalchemy.org/)
- **Database Driver**: PyMySQL
- **Data Manipulation**: [Pandas](https://pandas.pydata.org/)
- **Configuration**: python-dotenv

## Prerequisites

- **Python 3.8+**
- **MySQL Server** (running locally or remotely)
- Basic terminal knowledge

## Setup and Installation

### 1. Clone or Download the Repository
Navigate to the root directory `d:\retail_etl_fastapi 2` (or wherever you downloaded the code).

### 2. Set Up a Virtual Environment (Optional but Recommended)
```bash
python -m venv venv
```
Activate the virtual environment:
- **Windows**: `.\venv\Scripts\activate`
- **Linux/Mac**: `source venv/bin/activate`

### 3. Install Dependencies
Install all required Python packages using `pip`:
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a `.env` file in the root directory (if not already present or needs modification). Format your local database credentials like this:
```ini
MYSQL_USER=your_username
MYSQL_PASSWORD=your_password
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_DB=retail_db
CSV_FILE=data/feb_2026_sales.csv
```
*(Ensure that "data/feb_2026_sales.csv" exists containing your raw data.)*

## Running the Application

Start the local server using Uvicorn:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8080 --reload
```
*Note: Include `--reload` if you are actively tweaking python logic and want the server to reboot instantly on code save.*

The moment the server successfully starts natively:
1. It verifies/creates the database.
2. It verifies/creates the tables.
3. It performs the complete Pandas extraction and SQL loads the `CSV_FILE` data automatically. 
4. The API waits for incoming requests.

## Accessing the API Documentation

FastAPI provides an automatic, interactive API documentation interface based on OpenAPI. To view all available routes, models, and independently test them, navigate your browser to:

- **Swagger UI**: [http://localhost:8080/docs](http://localhost:8080/docs)
- **ReDoc**: [http://localhost:8080/redoc](http://localhost:8080/redoc)

### Primary Endpoints
* `/users/` : GET (with filters), POST, PUT, DELETE
* `/products/` : GET (with filters), POST, PUT, DELETE
* `/orders/` : GET (with filters), POST, PUT, DELETE
* `/order-items/` : GET (with filters), POST, PUT, DELETE
* `/reports/sales` : GET (Outputs `sales_report.csv` file using robust joins & filtering parameters)

## Project Structure Overview

```text
retail_etl_fastapi 2/
├── app/
│   ├── crud/            # Contains CRUD operations (user_crud, order_crud, etc.) interacting with the database
│   ├── models/          # SQLAlchemy definitions formatting MySQL tables
│   ├── routers/         # API endpoints mapping URLs to CRUD operations
│   ├── schemas/         # Pydantic templates strictly typing incoming/outgoing JSON loads
│   ├── services/        # Contains ETL pipeline and the initialization Startup scripts
│   ├── utils/           # Helper scripts (like dataframe_to_csv converters)
│   ├── config.py        # Connects '.env' to Python variables globally
│   ├── database.py      # Engine and SessionLocal creators for SQLAlchemy
│   └── main.py          # The core FastAPI router initialization and Startup Event Trigger
├── data/
│   └── feb_2026_sales.csv # The core read-only data layer ingested routinely.
├── venv/                # Your local virtual environment
├── .env                 # Secret configurations (Do not commit to GitHub)
├── requirements.txt     # Python package requirements list
├── project_documentation.txt # Highly detailed internal breakdown on component specific purposes
└── README.md            # You are reading this!
```
