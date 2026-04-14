from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import asyncio

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello World"}

async def fake_data_streamer():
    for i in range(10):
        yield f"data: Hello World {i}\n\n"
        await asyncio.sleep(0.5)

@app.post("/analyze")
async def analyze(url: dict):
    return StreamingResponse(fake_data_streamer(), media_type="text/event-stream")
