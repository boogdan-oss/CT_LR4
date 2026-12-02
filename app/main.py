import os

from fastapi import FastAPI

app = FastAPI(title="Cloud Containers Lab", version="1.0")


@app.get("/")
def index():
    return {"message": "FastAPI in Docker", "version": "v3"}


@app.get("/health")
def health():
    return {"status": "ok", "version": "v2 health"}


@app.get("/info")
def info():
    return {
        "environment": os.getenv("APP_ENV", "local"),
        "student_group": os.getenv("STUDENT_GROUP", "not-set"),
    }
