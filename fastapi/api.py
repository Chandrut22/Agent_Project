from fastapi import FastAPI
import uvicorn

app = FastAPI()

# Path parameters
@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str | None = None):

    return {"item_id": item_id, "q": q}

# Query parameters
@app.get("/users/")
async def read_user(skip: int = 0, limit: int = 10):

    return {"skip": skip, "limit": limit}

if __name__ == "__main__":
    # Run the FastAPI application using uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)