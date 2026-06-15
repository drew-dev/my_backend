from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Backend is working"}

@app.get("/status")
def status():
    return {
        "app": "My Backend",
        "status": "running",
        "version": "1.0"
    }















