from fastapi import FastAPI

app = FastAPI()

# Middleware
@app.middleware("http")
async def add_process_time_header(request, call_next):
    response = await call_next(request)
    return response

# Routes
@app.get("/")
async def read_root():
    return {"message": "FastAPI is running..."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
