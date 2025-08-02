from fastapi import FastAPI, HTTPException, Depends, Query, Path
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional
import uvicorn
from datetime import datetime
import uuid

# Create FastAPI app instance
app = FastAPI(
    title="FastAPI Demo",
    description="A comprehensive FastAPI demo application with various endpoints and features",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class User(BaseModel):
    id: Optional[str] = None
    name: str = Field(..., min_length=1, max_length=100, description="User's full name")
    email: str = Field(..., description="User's email address")
    age: Optional[int] = Field(None, ge=0, le=150, description="User's age")
    is_active: bool = Field(default=True, description="Whether the user is active")
    created_at: Optional[datetime] = None

class UserCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: str
    age: Optional[int] = Field(None, ge=0, le=150)
    is_active: bool = True

class UserUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    email: Optional[str] = None
    age: Optional[int] = Field(None, ge=0, le=150)
    is_active: Optional[bool] = None

class Item(BaseModel):
    id: Optional[str] = None
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    price: float = Field(..., gt=0)
    category: str = Field(..., min_length=1, max_length=50)
    in_stock: bool = True
    created_at: Optional[datetime] = None

# In-memory storage (in a real app, you'd use a database)
users_db = {}
items_db = {}

# Dependency to get user by ID
def get_user(user_id: str = Path(..., description="The ID of the user to get")):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    return users_db[user_id]

# Root endpoint
@app.get("/")
async def root():
    """Root endpoint that returns a welcome message"""
    return {
        "message": "Welcome to FastAPI Demo!",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }

# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "fastapi-demo"
    }

# User endpoints
@app.post("/users/", response_model=User, status_code=201)
async def create_user(user: UserCreate):
    """Create a new user"""
    user_id = str(uuid.uuid4())
    user_dict = user.dict()
    user_dict["id"] = user_id
    user_dict["created_at"] = datetime.now()
    
    # Check if email already exists
    for existing_user in users_db.values():
        if existing_user["email"] == user.email:
            raise HTTPException(status_code=400, detail="Email already registered")
    
    users_db[user_id] = user_dict
    return User(**user_dict)

@app.get("/users/", response_model=List[User])
async def get_users(
    skip: int = Query(0, ge=0, description="Number of users to skip"),
    limit: int = Query(10, ge=1, le=100, description="Maximum number of users to return"),
    active_only: bool = Query(False, description="Filter only active users")
):
    """Get all users with optional filtering and pagination"""
    users = list(users_db.values())
    
    if active_only:
        users = [user for user in users if user["is_active"]]
    
    return [User(**user) for user in users[skip:skip + limit]]

@app.get("/users/{user_id}", response_model=User)
async def get_user_by_id(user: dict = Depends(get_user)):
    """Get a specific user by ID"""
    return User(**user)

@app.put("/users/{user_id}", response_model=User)
async def update_user(user_update: UserUpdate, user: dict = Depends(get_user)):
    """Update a user"""
    user_id = user["id"]
    update_data = user_update.dict(exclude_unset=True)
    
    for field, value in update_data.items():
        users_db[user_id][field] = value
    
    return User(**users_db[user_id])

@app.delete("/users/{user_id}")
async def delete_user(user: dict = Depends(get_user)):
    """Delete a user"""
    user_id = user["id"]
    del users_db[user_id]
    return {"message": "User deleted successfully"}

# Item endpoints
@app.post("/items/", response_model=Item, status_code=201)
async def create_item(item: Item):
    """Create a new item"""
    item_id = str(uuid.uuid4())
    item_dict = item.dict()
    item_dict["id"] = item_id
    item_dict["created_at"] = datetime.now()
    
    items_db[item_id] = item_dict
    return Item(**item_dict)

@app.get("/items/", response_model=List[Item])
async def get_items(
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    limit: int = Query(10, ge=1, le=100, description="Maximum number of items to return"),
    category: Optional[str] = Query(None, description="Filter by category"),
    in_stock: Optional[bool] = Query(None, description="Filter by stock availability")
):
    """Get all items with optional filtering and pagination"""
    items = list(items_db.values())
    
    if category:
        items = [item for item in items if item["category"] == category]
    
    if in_stock is not None:
        items = [item for item in items if item["in_stock"] == in_stock]
    
    return [Item(**item) for item in items[skip:skip + limit]]

@app.get("/items/{item_id}", response_model=Item)
async def get_item_by_id(item_id: str = Path(..., description="The ID of the item to get")):
    """Get a specific item by ID"""
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return Item(**items_db[item_id])

# Statistics endpoint
@app.get("/stats")
async def get_stats():
    """Get application statistics"""
    return {
        "total_users": len(users_db),
        "active_users": len([u for u in users_db.values() if u["is_active"]]),
        "total_items": len(items_db),
        "items_in_stock": len([i for i in items_db.values() if i["in_stock"]]),
        "categories": list(set(item["category"] for item in items_db.values())),
        "timestamp": datetime.now().isoformat()
    }

# Error handling example
@app.get("/error-demo")
async def error_demo(error_type: str = Query("not_found", description="Type of error to demonstrate")):
    """Demonstrate different types of HTTP errors"""
    if error_type == "not_found":
        raise HTTPException(status_code=404, detail="Resource not found")
    elif error_type == "bad_request":
        raise HTTPException(status_code=400, detail="Bad request")
    elif error_type == "unauthorized":
        raise HTTPException(status_code=401, detail="Unauthorized")
    elif error_type == "forbidden":
        raise HTTPException(status_code=403, detail="Forbidden")
    elif error_type == "server_error":
        raise HTTPException(status_code=500, detail="Internal server error")
    else:
        return {"message": "No error occurred"}

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
