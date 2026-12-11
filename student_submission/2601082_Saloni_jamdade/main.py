from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def home():
    return {
        "message": "welcome"
    }

@app.get("/health")
def health():
    return{
        "message":"server health is good"
    }

@app.post("/add")
def add(a:int,b:int):
    return{
        "message":a+b
    }

@app.post("/subtract")
def subtract(a:int,b:int):
    return{
        "message":a-b
    }

@app.post("/divide")
def divide(a:int,b:int):
    return{
        "message":a/b
    }

@app.post("/multiply")
def multiply(a:int,b:int):
    return{
        "message":a*b
    }

