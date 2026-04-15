from fastapi import FastAPI
import random

app = FastAPI()

@app.get("/random")
def get_random():
    num1 = random.randint(0, 100)
    num2 = random.randint(0, 100)

    return {
        "number1": num1,
        "number2": num2
    }