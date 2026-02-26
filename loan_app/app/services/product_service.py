from sqlalchemy.orm import Session
from app.repositories.product_repository import ProductRepository
from app.models.loan_product import LoanProduct
from app.schemas.product_schema import LoanProductCreate, LoanProductUpdate
from app.exceptions.custom_exceptions import (
    LoanProductNotFoundException,
    DuplicateProductNameException,
)
from app.core.logger import logger


class ProductService:
    def __init__(self, db: Session):
        self.repo = ProductRepository(db)

    def create_product(self, data: LoanProductCreate) -> LoanProduct:
        if self.repo.get_by_name(data.product_name):
            raise DuplicateProductNameException(data.product_name)
        product = LoanProduct(
            product_name=data.product_name,
            interest_rate=data.interest_rate,
            max_amount=data.max_amount,
            tenure_months=data.tenure_months,
            description=data.description,
        )
        logger.info(f"Creating loan product: {data.product_name}")
        return self.repo.create(product)

    def get_product(self, product_id: int) -> LoanProduct:
        product = self.repo.get_by_id(product_id)
        if not product:
            raise LoanProductNotFoundException(product_id)
        return product

    def get_all_products(self, skip: int = 0, limit: int = 10) -> list[LoanProduct]:
        return self.repo.get_all(skip, limit)

    def update_product(self, product_id: int, data: LoanProductUpdate) -> LoanProduct:
        if not self.repo.get_by_id(product_id):
            raise LoanProductNotFoundException(product_id)
        updated = self.repo.update(product_id, data.model_dump(exclude_none=True))
        logger.info(f"Updated loan product id={product_id}")
        return updated

    def delete_product(self, product_id: int) -> LoanProduct:
        product = self.repo.delete(product_id)
        if not product:
            raise LoanProductNotFoundException(product_id)
        logger.info(f"Deleted loan product id={product_id}")
        return product
