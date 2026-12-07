#This is code from github actions to practice github actions
from fastapi import FastAPI

# Create FastAPI application
app = FastAPI()

# Home route
@app.get("/")
def home():
    return {"message": "Welcome to FastAPI!"}


# About route
@app.get("/about")
def about():
    return {"message": "This is my first FastAPI application"}


# User route
@app.get("/user")
def get_user():
    return {
        "name": "Saish",
        "role": "Python Developer",
        "age": 23
    }
