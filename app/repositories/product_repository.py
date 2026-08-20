import uuid

from sqlalchemy.orm import Session

from app.models.product import Product


class ProductRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, product_id: uuid.UUID) -> Product | None:
        return self.db.query(Product).filter(Product.id == product_id).first()

    def list_by_user(self, user_id: uuid.UUID) -> list[Product]:
        return self.db.query(Product).filter(Product.user_id == user_id).all()

    def create(self, user_id: uuid.UUID, data: dict) -> Product:
        product = Product(user_id=user_id, **data)
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product

    def update(self, product: Product, data: dict) -> Product:
        for key, value in data.items():
            setattr(product, key, value)
        self.db.commit()
        self.db.refresh(product)
        return product

    def delete(self, product: Product) -> None:
        self.db.delete(product)
        self.db.commit()