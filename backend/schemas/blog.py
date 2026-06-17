from pydantic import BaseModel, Field
from datetime import datetime


class BlogAuthorLiteSchema(BaseModel):
    id: int
    username: str

    class Config:
        orm_mode = True

class BlogCreateSchema(BaseModel):
    title: str = Field(..., min_length=4, max_length=50)
    content: str = Field(..., min_length=4)
    is_active: bool


class BlogSingleViewSchema(BaseModel):
    id: int
    title: str
    content: str
    is_active: bool
    created_at: datetime
    author_id: int

    lekhok: BlogAuthorLiteSchema

    class Config:
        orm_mode = True

class BlogListViewSchema(BaseModel):
    id: int
    title: str
    author_id: int
    
    lekhok: BlogAuthorLiteSchema

    class Config:
        orm_mode = True

class BlogPaginationViewSchema(BaseModel):
    items: list[BlogListViewSchema] = Field(default_factory=list)
    page: int
    size: int
    total: int


class BlogListFilterSchema(BaseModel):
    page: int = Field(default=1, ge=1)
    size: int = Field(default=10, ge=1, le=30)
    search: str = None

    # TODO: calculate offset


class BlogUpdateSchema(BaseModel):
    title: str | None = Field(None, min_length=4, max_length=50)
    content: str | None = Field(None, min_length=4)
    is_active: bool | None = None

class BlogUpdateResponseSchema(BaseModel):
    message: str
    data: BlogSingleViewSchema