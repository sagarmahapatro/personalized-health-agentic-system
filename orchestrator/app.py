from fastapi import FastAPI
from graph import workflow

app = FastAPI()

@app.post("/run")
def run_pipeline(input: str):
    result = workflow.invoke({"input": input})
    return result
