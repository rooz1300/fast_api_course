# Import FastAPI framework
from fastapi import FastAPI , Body
from pydantic import BaseModel

class create_post(BaseModel):
    title: str
    content: str




import uvicorn
app = FastAPI()

# Initialize FastAPI application instance
app = FastAPI()

# Define a GET endpoint at the root path
@app.get("/blog/{slug}")
async def read_root(slug: str, is_private: bool ):
    # Return a JSON response with a greeting message
    return {"Hello": "World", "slug": slug, "is_private": is_private}
@app.post("/create_blog")
async def create_blog(post: create_post = Body()):
    return post

if __name__ == "__main__":
    # Run the FastAPI application using Uvicorn server
    uvicorn.run(app, host="127.0.0.1", port=8000)








