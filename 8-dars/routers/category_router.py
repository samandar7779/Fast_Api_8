
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends,APIRouter
from schems import (CategoryCreate, CategoryResponse, CategoryPartialUpdate, CategoryDeleteResponse)
from database import get_db
import crud



router=APIRouter(tags=['Category'])

@router.post('/category', response_model=CategoryResponse)
async def create_category(
    category: CategoryCreate,
    db: AsyncSession = Depends(get_db)
):
    return await crud.create_category(category, db)


@router.get('/categories', response_model=list[CategoryResponse])
async def get_categories(db: AsyncSession = Depends(get_db)):
    return await crud.get_categories(db)


@router.put('/categories/{categories_id}', response_model=CategoryResponse)
async def update_categories(
    categories_id: int,
    categories: CategoryCreate,
    db: AsyncSession = Depends(get_db)
):
    return await crud.update_categories(categories_id, categories, db)

@router.patch('/{categories_id}', response_model=CategoryResponse)
async def update_news(
    categories_id: int,
    news: CategoryPartialUpdate,
    db: AsyncSession = Depends(get_db)
):
    return await crud.partial_news(categories_id, news, db)
@router.delete('/category/{category_id}', response_model=CategoryDeleteResponse)
async def delete_category(category_id: int, db: AsyncSession = Depends(get_db)):
    return await crud.delete_category(category_id, db)