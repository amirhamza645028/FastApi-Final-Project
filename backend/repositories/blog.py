from time import time
from fastapi import HTTPException, status
from sqlalchemy.orm import Session, joinedload
from schemas.blog import BlogCreateSchema, BlogListFilterSchema, BlogUpdateSchema
from db.models.blog import Blog


class BlogRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create_blog(self, data: BlogCreateSchema, author_id: int) -> None:
        slug = f"{data.title.lower().replace(' ', '-')}-{hash(int(time()))}"
        db_blog = Blog(**data.dict(), slug=slug, author_id=author_id)
        try:
            self.db.add(db_blog)
            self.db.commit()
            self.db.refresh(db_blog)
        except Exception as e:
            self.db.rollback()
            print("Error creating blog : ", e)

    def get_single_blog(self, blog_id: int) -> dict:
        data = self.db.query(Blog).filter(Blog.id == blog_id).first()
        if not data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Blog not found"
            )
        return data

    def get_all_blogs(self, filter: BlogListFilterSchema) -> tuple:
        offset = (filter.page - 1) * filter.size

        query = self.db.query(Blog).options(joinedload(Blog.lekhok))

        if filter.search:
            query = query.filter(Blog.title.ilike(f"%{filter.search}%"))
        
        total = query.count() # ex: 30
        items = query.offset(offset).limit(filter.size).all() # actual db row

        return total, items

    def update_blog(self, blog_id: int, payload: BlogUpdateSchema) -> Blog:
        blog = self.get_single_blog(blog_id=blog_id)

        if payload.title:
            blog.title = payload.title
        if payload.content:
            blog.content = payload.content
        if payload.is_active:
            blog.is_active = payload.is_active

        self.db.add(blog)
        self.db.commit()
        self.db.refresh(blog)

        return blog
    
    def delete_blog(self, blog_id: int) -> None:
        blog = self.get_single_blog(blog_id=blog_id)
        self.db.delete(blog)
        self.db.commit()

def provide_blog_repository(db: Session) -> BlogRepository:
    return BlogRepository(db)