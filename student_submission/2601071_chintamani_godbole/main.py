from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "API is running"}

@app.post("/addition")
def addition(num1:int,num2:int):
    return{"result":num1 + num2}

@app.post("/subtraction")
def addition(num1:int,num2:int):
    return{"result":num1 - num2}


@app.post("/multiply")
def addition(num1:int,num2:int):
    return{"result":num1 * num2}


@app.post("/division")
def addition(num1:int,num2:int):
    if num2==0:
        return{"Division by zero not allowed"}

        return{"division":num1 / num2}

    
