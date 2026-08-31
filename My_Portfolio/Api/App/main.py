from fastapi import FastAPI

# Create FastAPI app instance
app = FastAPI(title="AI Portfolio API")

# Define a simple GET endpoint
@app.get("/")
def read_root():
    return {"message": "Hello World"}