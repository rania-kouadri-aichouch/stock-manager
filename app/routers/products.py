import uuid

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user
from app.database.session import get_db
from app.repositories.product_repository import ProductRepository
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse
from app.services.product_service import ProductService

router = APIRouter(prefix="/products", tags=["products"])


def get_product_service(db: Session = Depends(get_db)) -> ProductService:
    return ProductService(ProductRepository(db))


@router.post("", response_model=ProductResponse, status_code=201)
def create_product(
    data: ProductCreate,
    current_user=Depends(get_current_user),
    service: ProductService = Depends(get_product_service),
):
    return service.create(current_user.id, data)


@router.get("", response_model=list[ProductResponse])
def list_products(
    current_user=Depends(get_current_user),
    service: ProductService = Depends(get_product_service),
):
    return service.list_all(current_user.id)


@router.get("/{product_id}", response_model=ProductResponse)
def get_product(
    product_id: uuid.UUID,
    current_user=Depends(get_current_user),
    service: ProductService = Depends(get_product_service),
):
    return service.get(product_id, current_user.id)


@router.put("/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: uuid.UUID,
    data: ProductUpdate,
    current_user=Depends(get_current_user),
    service: ProductService = Depends(get_product_service),
):
    return service.update(product_id, current_user.id, data)


@router.delete("/{product_id}", status_code=204)
def delete_product(
    product_id: uuid.UUID,
    current_user=Depends(get_current_user),
    service: ProductService = Depends(get_product_service),
):
    service.delete(product_id, current_user.id)