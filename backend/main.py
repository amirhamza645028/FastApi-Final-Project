from fastapi import FastAPI, Depends
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from db.models.user import User
from repositories.user import UserRepository

from core.config import settings
from apis.base import base_router
from utils.consts import UPLOAD_FOLDER


app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.PROJECT_VERSION
)

app.mount("/static", StaticFiles(directory=UPLOAD_FOLDER), name="static")

app.include_router(base_router)

origins = [
   "http://localhost:3000",  # Frontend during development
   "https://your-frontend-domain.com",  # Production frontend
   "*",  # Allow all origins (use cautiously)
]

# Adding CORSMiddleware to the FastAPI app
app.add_middleware(
   CORSMiddleware,
   allow_origins=origins,  # List of allowed origins
   allow_credentials=True,  # Allow cookies and credentials to be sent
   allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],  # Allowed HTTP methods
   allow_headers=["*"],  # Allowed headers
)



@app.get("/")
def hello_api():
    return {"msg":"Hello FastAPI"}

@app.get("/protected")
async def protected_route(
    current_user: User = Depends(UserRepository.get_current_user)
):
   return {"message": f"Hello {current_user.email}, you are authorized!"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)