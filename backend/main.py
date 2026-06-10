from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"status": "Prism is running"}