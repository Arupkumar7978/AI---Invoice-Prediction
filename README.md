# AI - Invoice Prediction Backend

This repository contains the backend services for an AI-powered Invoice Prediction application. It's built using FastAPI, SQLAlchemy with an asynchronous PostgreSQL database, and Alembic for database migrations. The application includes user authentication, secure file uploads to cloud storage (e.g., Cloudflare R2 or S3-compatible services), and a foundation for integrating AI models for invoice processing.

## Features

- **User Authentication**: Secure user registration, login, and token refresh using JWT.
- **Role-Based Access Control**: User roles (ADMIN, ANALYST, POWER_USER, VIEWER) are defined.
- **Asynchronous Database Operations**: Utilizes `asyncio` with SQLAlchemy for non-blocking database interactions.
- **Database Migrations**: Managed with Alembic for schema evolution.
- **Cloud Storage Integration**: Supports uploading files to S3-compatible object storage (e.g., Cloudflare R2) with pre-signed URLs for secure and temporary access.
- **Modular API Design**: Organized API endpoints using FastAPI's `APIRouter`.

## Technologies Used

- **Framework**: FastAPI
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy (async)
- **Migrations**: Alembic
- **Authentication**: JSON Web Tokens (JWT)
- **Data Validation**: Pydantic
- **Cloud Storage**: Boto3 (for S3/R2 interaction)
- **Python Version**: 3.9+ (recommended)

## Getting Started

Follow these instructions to set up and run the project locally.

### Prerequisites

- Python 3.9+
- PostgreSQL database server
- `pip` (Python package installer)

### Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/your-username/AI-Invoice-Prediction.git
    cd AI-Invoice-Prediction
    ```

2.  **Create a virtual environment and activate it:**

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    # Note: A requirements.txt file is assumed. If not present, you'll need to install:
    # pip install fastapi uvicorn sqlalchemy asyncpg psycopg2-binary alembic pydantic python-jose python-multipart boto3
    ```

### Configuration

Create a `.env` file in the root directory of the project based on the example below. This file will hold your environment variables.

```ini
# Database Configuration
DB_USER=your_db_user
DB_PASSWORD=your_db_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=your_database_name
PGSSLMODE=disable # or 'require' if your PostgreSQL requires SSL

# JWT Configuration
JWT_SECRET_KEY=your_super_secret_jwt_key # Generate a strong, random key
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_MINUTES=10080 # 7 days

# Cloud Storage (e.g., Cloudflare R2, AWS S3)
CLOUD_STORAGE_BUCKET_NAME=your-bucket-name
CLOUD_STORAGE_ACCESS_KEY_ID=your_access_key_id
CLOUD_STORAGE_SECRET_ACCESS_KEY=your_secret_access_key
CLOUD_STORAGE_ENDPOINT_URL=https://your-account-id.r2.cloudflarestorage.com # or AWS S3 endpoint
```

### Database Migrations

Apply the database migrations using Alembic:

```bash
alembic upgrade head
```

### Running the Application

Start the FastAPI application using Uvicorn:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API documentation will be available at `http://localhost:8000/docs` (Swagger UI) or `http://localhost:8000/redoc` (ReDoc).

## API Endpoints

### Authentication

- `POST /api/v1/auth/register`: Register a new user.
- `POST /api/v1/auth/login`: Log in a user and receive access and refresh tokens.
- `POST /api/v1/auth/refresh`: Refresh an expired access token using a refresh token.

### Upload

- `POST /api/v1/upload/generate-url`: Generate a pre-signed URL for direct file upload to cloud storage.
- `POST /api/v1/upload/`: Upload a file directly to the backend, which then forwards it to cloud storage.

## Project Structure

```
AI - Invoice Prediction/
├── alembic/                 # Alembic migration scripts
│   ├── versions/            # Database migration files
│   └── env.py               # Alembic environment configuration
├── app/
│   ├── api/
│   │   └── v1/
│   │       ├── endpoints/   # API endpoint definitions (auth, upload)
│   │       └── __init__.py
│   ├── core/                # Core configurations (settings, database, JWT)
│   ├── models/              # SQLAlchemy models
│   ├── repositories/        # Database interaction logic
│   ├── schemas/             # Pydantic schemas for request/response validation
│   ├── services/            # Business logic and external service integrations (auth, storage)
│   └── main.py              # Main FastAPI application entry point
├── .env.example             # Example environment variables file
├── .gitignore               # Git ignore file
├── alembic.ini              # Alembic configuration
├── README.md                # This file
└── requirements.txt         # Project dependencies (assumed)
```

## Contributing

Contributions are welcome! Please feel free to open issues or submit pull requests.
