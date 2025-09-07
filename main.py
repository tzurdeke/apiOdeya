from typing import Optional

from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: Optional[str] = None):
    return {"item_id": item_id, "q": q}
    
@app.get("/sum")
def sum_two(a: float, b: float):
    try:
        return {"a": a, "b": b, "sum": a + b}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
