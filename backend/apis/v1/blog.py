from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from db.models.user import User
from repositories.user import UserRepository
from db.session import get_db
from schemas.blog import (
    BlogCreateSchema,
    BlogSingleViewSchema,
    BlogPaginationViewSchema,
    BlogListFilterSchema,
    BlogUpdateResponseSchema,
    BlogUpdateSchema,
)

from repositories.blog import provide_blog_repository

router = APIRouter()

@router.post("")
async def create_blog(
    payload: BlogCreateSchema,
    db: Session = Depends(get_db),
    current_user: User = Depends(UserRepository.get_current_user)
):
    repo = provide_blog_repository(db=db)
    repo.create_blog(data=payload, author_id = current_user.id)

    return {
        "message": "Blog created successfully"
    }

@router.get("/{blog_id}", response_model=BlogSingleViewSchema)
async def get_single_blog(
    blog_id: int,
    db: Session = Depends(get_db)
):
    repo = provide_blog_repository(db=db)
    blog_data = repo.get_single_blog(blog_id)

    print(blog_data.lekhok.email)

    return blog_data

@router.get("", response_model=BlogPaginationViewSchema)
async def get_all_blogs(
    filter: BlogListFilterSchema = Depends(),
    db: Session = Depends(get_db)
):
    repo = provide_blog_repository(db=db)
    total, items = repo.get_all_blogs(filter=filter)
    
    return BlogPaginationViewSchema(
        items=items,
        page=filter.page,
        size=filter.size,
        total=total
    )

@router.patch(
    "/{blog_id}",
    response_model=BlogUpdateResponseSchema
)
async def update_blog(blog_id: int , payload: BlogUpdateSchema, db: Session = Depends(get_db)):
    repo = provide_blog_repository(db=db)
    updated_blog = repo.update_blog(blog_id=blog_id, payload=payload)

    return BlogUpdateResponseSchema(
        message="Blog updated successfully",
        data=updated_blog
    )

@router.delete("/{blog_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_blog(blog_id: int, db: Session = Depends(get_db)):
    repo = provide_blog_repository(db=db)
    repo.delete_blog(blog_id=blog_id)