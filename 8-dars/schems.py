from pydantic import BaseModel
from typing import Optional
class CategoryCreate(BaseModel):
    name:str


class CategoryResponse(BaseModel):
    id:int
    news:list["NewResponse"]
    class Config:
        from_attributes=True




class NewCreate(BaseModel):
    name:str
    title:str
    content:str
    image:Optional[str]=None
    video:Optional[str]=None
    author:str
class NestedCategoryForBook(BaseModel):
    name:str


class NewResponse(BaseModel):
    id:int
    category:NestedCategoryForBook
    class Config:
        from_attributes=True

class NewPartialUpdate(BaseModel):
    name:Optional[str]=None
    title:Optional[str]=None
    content:Optional[str]=None
    image:Optional[str]=None
    video:Optional[str]=None
    author:Optional[str]=None

class CategoryPartialUpdate(BaseModel):
    name:Optional[str]=None
class NewDeleteResponse(BaseModel):
    messege:str
class CategoryDeleteResponse(BaseModel):
    messege:str




