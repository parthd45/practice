from fastapi import FastAPI

app = FastAPI()

@app.post("/addition")
def add(num1 : int, num2: int):
    return {
        'result': num1 + num2
        }

@app.post("/subtraction")
def sub(num1 : int,num2 :int):
    return {
        'result':num1 - num2 
    }

@app.post("/multiplication")
def sub(num1 : int,num2 :int):
    return {
        'result':num1 * num2 
    }

@app.post("/division")
def div(num1 :int,num2 :int):
    return {
        'result':num1//num2
    }