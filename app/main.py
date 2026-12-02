from fastapi import FastAPI, HTTPException

app = FastAPI(title="Three-Number Multiplier API")

@app.get("/multiply")
def multiply_three_numbers(num1: float, num2: float, num3: float):
    """
    Multiplies three numbers provided as query parameters.
    """
    try:
        result = num1 * num2 * num3
        return {
            "inputs": {
                "num1": num1,
                "num2": num2,
                "num3": num3
            },
            "result": result
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Calculation error: {str(e)}")