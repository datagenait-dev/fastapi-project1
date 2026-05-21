from fastapi import FastAPI
import os

app = FastAPI()

SECRET_KEY = os.getenv("SECRET_KEY")

@app.get("/")
def home():
    return {
        "message": "API is running",
        "secret_loaded": SECRET_KEY is not None
    }

@app.get("/hello")
def hello():
    return {
        "message": "Hello World"
    }