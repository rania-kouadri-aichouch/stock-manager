import uuid

from fastapi import HTTPException, status

from app.repositories.product_repository import ProductRepository


class ProductService:
    def __init__(self, repository: ProductRepository):
        self.repository = repository

    def _get_owned_or_404(self, product_id: uuid.UUID, user_id: uuid.UUID):
        product = self.repository.get_by_id(product_id)
        if not product:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
        if product.user_id != user_id:
            # 404 plutôt que 403 : on ne révèle même pas l'existence du produit d'un autre user
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
        return product

    def create(self, user_id: uuid.UUID, data):
        return self.repository.create(user_id, data.model_dump())

    def list_all(self, user_id: uuid.UUID):
        return self.repository.list_by_user(user_id)

    def get(self, product_id: uuid.UUID, user_id: uuid.UUID):
        return self._get_owned_or_404(product_id, user_id)

    def update(self, product_id: uuid.UUID, user_id: uuid.UUID, data):
        product = self._get_owned_or_404(product_id, user_id)
        updates = data.model_dump(exclude_unset=True)
        return self.repository.update(product, updates)

    def delete(self, product_id: uuid.UUID, user_id: uuid.UUID):
        product = self._get_owned_or_404(product_id, user_id)
        self.repository.delete(product)