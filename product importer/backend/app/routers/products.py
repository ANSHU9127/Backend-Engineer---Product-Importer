
from fastapi import APIRouter, Depends
from app.database import SessionLocal
from app.models.product import Product

router = APIRouter(prefix="/products", tags=["Products"])

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.get("/")
def list_products(db=Depends(get_db)):
    return db.query(Product).all()

@router.post("/")
def create_product(p: dict, db=Depends(get_db)):
    prod = Product(**p)
    db.add(prod)
    db.commit()
    db.refresh(prod)
    return prod
