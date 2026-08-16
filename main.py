# Import FastAPI framework
from fastapi import FastAPI
import uvicorn
app = FastAPI()

# Initialize FastAPI application instance
app = FastAPI()

# Define a GET endpoint at the root path
@app.get("/")
async def read_root():
    # Return a JSON response with a greeting message
    return {"Hello": "World"}

if __name__ == "__main__":
    # Run the FastAPI application using Uvicorn server
    uvicorn.run(app, host="127.0.0.1", port=8000)






