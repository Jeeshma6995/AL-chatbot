from fastapi import FastAPI
import json
from llm import callingllm
app = FastAPI()

@app.get("/")
def read_root(msg):
    ans=callingllm(msg)
    return ans

@app.get("/data/")
def read_data():
    f="data.json"
    with open(f) as file_obj:
        contents=json.load(file_obj)
        return contents