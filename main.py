from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}


@app.get("/about")
def about():
    return {"about": "This is my FastAPI project"}


@app.get("/contact")
def contact():
    return {
        "email": "datagenait@gmail.com",
        "phone": "1234567890"
    }


@app.get("/users")
def users():
    return [
        {"id": 1, "name": "Deni"},
        {"id": 2, "name": "Ravi"}
    ]