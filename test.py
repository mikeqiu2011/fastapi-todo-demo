from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# 定义数据模型
class Item(BaseModel):
    name: str
    price: float
    description: str = None

# 根路径
@app.get("/")
def read_root():
    return {"message": "Hello FastAPI!"}

# 带参数路径
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "query": q}

# POST 方法：创建 item
@app.post("/items/")
def create_item(item: Item):
    return {"received_item": item}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)