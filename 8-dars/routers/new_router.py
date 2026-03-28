from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends,APIRouter, UploadFile
from schems import (NewCreate, NewResponse,NewPartialUpdate, NewDeleteResponse)
from database import get_db
import crud
from typing import  Optional
router=APIRouter(tags=['New'], prefix='/new')

@router.post('/', response_model=NewResponse)
async def create_news(
    name: str,
    title: str,
    content: str,
    category_id: int,
    image: Optional[UploadFile] = None,
    video: Optional[UploadFile] = None,
    db: AsyncSession = Depends(get_db)
):
    news = NewCreate(
        name=name,
        title=title,
        content=content,
        category_id=category_id
    )
    return await crud.create_news(news, db, image, video)


@router.get('/', response_model=list[NewResponse])
async def get_news(db: AsyncSession = Depends(get_db)):
    return await crud.get_news(db)


@router.put('/{news_id}', response_model=NewResponse)
async def update_news(
    news_id: int,
    news: NewCreate,
    db: AsyncSession = Depends(get_db)
):
    return await crud.update_news(news_id, news, db)


@router.patch('/{news_id}', response_model=NewResponse)
async def update_news(
    news_id: int,
    news: NewPartialUpdate,
    db: AsyncSession = Depends(get_db)
):
    return await crud.partial_news(news_id, news, db)


@router.delete('/{news_id}',response_model=NewDeleteResponse)
async def delete_news(news_id: int, db: AsyncSession = Depends(get_db)):
    return await crud.delete_news(news_id, db)