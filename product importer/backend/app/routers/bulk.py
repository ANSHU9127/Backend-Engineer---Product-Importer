
from fastapi import APIRouter, Depends
from app.database import SessionLocal
from app.models.product import Product

router = APIRouter(prefix="/bulk", tags=["Bulk"])

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.delete("/delete-all")
def delete_all(db=Depends(get_db)):
    db.query(Product).delete()
    db.commit()
    return {"deleted": True}
