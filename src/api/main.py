from fastapi import FastAPI, Request
from src.detectors.analyzer import analyze_log

app = FastAPI()

@app.post("/analyze")
async def analyze(request: Request):
    data = await request.json()
    log_entry = data.get("log")
    result = analyze_log(log_entry)
    return {"threat": result}
