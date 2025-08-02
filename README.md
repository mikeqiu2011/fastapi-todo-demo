# FastAPI Demo

A comprehensive FastAPI demo application showcasing various features and best practices.

## Features

- **RESTful API**: Complete CRUD operations for users and items
- **Data Validation**: Using Pydantic models with field validation
- **Interactive Documentation**: Auto-generated API docs with Swagger UI and ReDoc
- **Error Handling**: Comprehensive HTTP error responses
- **Query Parameters**: Pagination, filtering, and search capabilities
- **Dependencies**: FastAPI dependency injection system
- **CORS Support**: Cross-origin resource sharing enabled
- **Health Checks**: Application health monitoring endpoint

## Quick Start

### Prerequisites

- Python 3.11 or higher
- pip (Python package installer)

### Installation

1. Clone or navigate to the project directory:
```bash
cd fastapi_demo
```

2. Install dependencies:
```bash
pip install -e .
```

### Running the Application

#### Option 1: Using uvicorn directly
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

#### Option 2: Using the main script
```bash
python main.py
```

#### Option 3: Using the pyproject.toml configuration
```bash
uvicorn
```

The application will be available at:
- **API**: http://localhost:8000
- **Interactive Docs (Swagger UI)**: http://localhost:8000/docs
- **Alternative Docs (ReDoc)**: http://localhost:8000/redoc

## API Endpoints

### Root and Health
- `GET /` - Welcome message and API information
- `GET /health` - Health check endpoint
- `GET /stats` - Application statistics

### Users
- `POST /users/` - Create a new user
- `GET /users/` - Get all users (with pagination and filtering)
- `GET /users/{user_id}` - Get a specific user
- `PUT /users/{user_id}` - Update a user
- `DELETE /users/{user_id}` - Delete a user

### Items
- `POST /items/` - Create a new item
- `GET /items/` - Get all items (with pagination and filtering)
- `GET /items/{item_id}` - Get a specific item

### Error Demo
- `GET /error-demo` - Demonstrate different HTTP error responses

## Data Models

### User
```json
{
  "id": "uuid",
  "name": "string (1-100 chars)",
  "email": "string",
  "age": "integer (0-150, optional)",
  "is_active": "boolean",
  "created_at": "datetime"
}
```

### Item
```json
{
  "id": "uuid",
  "name": "string (1-100 chars)",
  "description": "string (optional)",
  "price": "float (> 0)",
  "category": "string (1-50 chars)",
  "in_stock": "boolean",
  "created_at": "datetime"
}
```

## Example Usage

### Create a User
```bash
curl -X POST "http://localhost:8000/users/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "age": 30,
    "is_active": true
  }'
```

### Get Users with Pagination
```bash
curl "http://localhost:8000/users/?skip=0&limit=10&active_only=true"
```

### Create an Item
```bash
curl -X POST "http://localhost:8000/items/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Laptop",
    "description": "High-performance laptop",
    "price": 999.99,
    "category": "Electronics",
    "in_stock": true
  }'
```

### Get Items by Category
```bash
curl "http://localhost:8000/items/?category=Electronics&in_stock=true"
```

## Development

### Project Structure
```
fastapi_demo/
├── main.py          # Main FastAPI application
├── pyproject.toml   # Project configuration and dependencies
└── README.md        # This file
```

### Adding New Features

1. **New Endpoints**: Add route decorators to the FastAPI app
2. **New Models**: Create Pydantic models for data validation
3. **Dependencies**: Use FastAPI's dependency injection system
4. **Error Handling**: Use HTTPException for proper error responses

### Testing

Install development dependencies:
```bash
pip install -e ".[dev]"
```

Run tests (when implemented):
```bash
pytest
```

## Key FastAPI Features Demonstrated

- **Automatic API Documentation**: Visit `/docs` for interactive Swagger UI
- **Request/Response Validation**: Using Pydantic models
- **Path Parameters**: Dynamic URL segments
- **Query Parameters**: Optional parameters with validation
- **Request Body**: JSON payload validation
- **Response Models**: Structured response formatting
- **Status Codes**: Proper HTTP status code usage
- **Dependencies**: Reusable dependency functions
- **Error Handling**: Custom exception handling
- **Middleware**: CORS support

## Next Steps

This demo can be extended with:
- Database integration (SQLAlchemy, async databases)
- Authentication and authorization
- File uploads
- WebSocket support
- Background tasks
- Caching
- Rate limiting
- Logging and monitoring

## License

This project is open source and available under the MIT License.
