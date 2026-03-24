from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class DivideInput(BaseModel):
    a: float
    b: float

@app.post("/divide")
def divide(data: DivideInput):
    return {
        "result": data.a / data.b
    }
