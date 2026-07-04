from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from src.model import SlimeAttention
app = FastAPI()
slime = SlimeAttention()
class FlowData(BaseModel):
    flows: List[float]
@app.post("/route")
def route(data: FlowData):
    import numpy as np
    return {"routed": slime.route(np.array(data.flows)).tolist()}