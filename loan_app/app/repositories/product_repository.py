from sqlalchemy.orm import Session
from app.models.loan_product import LoanProduct


class ProductRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, product: LoanProduct) -> LoanProduct:
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product

    def get_by_id(self, product_id: int) -> LoanProduct | None:
        return self.db.query(LoanProduct).filter(LoanProduct.id == product_id).first()

    def get_by_name(self, name: str) -> LoanProduct | None:
        return self.db.query(LoanProduct).filter(LoanProduct.product_name == name).first()

    def get_all(self, skip: int = 0, limit: int = 10) -> list[LoanProduct]:
        return self.db.query(LoanProduct).offset(skip).limit(limit).all()

    def update(self, product_id: int, updates: dict) -> LoanProduct | None:
        product = self.get_by_id(product_id)
        if not product:
            return None
        for key, value in updates.items():
            if value is not None:
                setattr(product, key, value)
        self.db.commit()
        self.db.refresh(product)
        return product

    def delete(self, product_id: int) -> LoanProduct | None:
        product = self.get_by_id(product_id)
        if not product:
            return None
        self.db.delete(product)
        self.db.commit()
        return product
