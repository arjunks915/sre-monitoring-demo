import random, time
from fastapi import FastAPI, HTTPException
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI()
Instrumentator().instrument(app).expose(app)  # adds /metrics

@app.get("/")
def root():
    return {"message": "hello"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/slow")
def slow():
    time.sleep(random.uniform(0.5, 2))
    return {"message": "that was slow"}

@app.get("/flaky")
def flaky():
    if random.random() < 0.3:  # fails 30% of the time
        raise HTTPException(status_code=500, detail="random failure")
    return {"message": "worked"}