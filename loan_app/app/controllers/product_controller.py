from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.schemas.product_schema import LoanProductCreate, LoanProductUpdate, LoanProductResponse
from app.services.product_service import ProductService

router = APIRouter(prefix="/loan-products", tags=["Loan Products"])


@router.post("/", response_model=LoanProductResponse, status_code=201)
def create_product(data: LoanProductCreate, db: Session = Depends(get_db)):
    return ProductService(db).create_product(data)


@router.get("/", response_model=List[LoanProductResponse])
def list_products(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return ProductService(db).get_all_products(skip, limit)


@router.get("/{product_id}", response_model=LoanProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    return ProductService(db).get_product(product_id)


@router.put("/{product_id}", response_model=LoanProductResponse)
def update_product(product_id: int, data: LoanProductUpdate, db: Session = Depends(get_db)):
    return ProductService(db).update_product(product_id, data)


@router.delete("/{product_id}", response_model=LoanProductResponse)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    return ProductService(db).delete_product(product_id)
