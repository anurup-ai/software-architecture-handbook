
# ============================================================
# FASTAPI APPLICATION - DOCKER HELLO WORLD
# ============================================================

from fastapi import FastAPI

app = FastAPI(
    title="Docker FastAPI Demo",
    description="A simple FastAPI application running inside Docker",
    version="1.0.0"
)


@app.get("/")
def hello_world():
    return {
        "message": "Hello World!",
        "application": "FastAPI running inside Docker"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
