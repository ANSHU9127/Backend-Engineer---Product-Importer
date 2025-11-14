
from app.celery_app import celery
from app.utils.progress import set_progress
from app.database import SessionLocal
from app.models.product import Product
import csv

@celery.task(bind=True)
def import_csv(self, path):
    db = SessionLocal()
    total = sum(1 for _ in open(path))
    with open(path) as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader):
            sku = row["sku"].lower().strip()
            product = db.query(Product).filter_by(sku=sku).first()
            if product:
                product.name = row.get("name", "")
                product.description = row.get("description", "")
            else:
                db.add(Product(
                    sku=sku,
                    name=row.get("name", ""),
                    description=row.get("description", ""),
                    active=True
                ))
            if i % 1000 == 0:
                db.commit()
            set_progress(self.request.id, int(i/total * 100))
    db.commit()
    set_progress(self.request.id, 100)
    return "done"
