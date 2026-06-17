from fastapi import APIRouter
from apis.v1.user import router as user_router
from apis.v1.blog import router as blog_router

base_router = APIRouter(prefix="/v1")


# register user router
base_router.include_router(
    user_router,
    prefix="/users",
    tags=["users"]
)

# register blog router
base_router.include_router(
    blog_router,
    prefix="/blogs",
    tags=["blogs"]
)
