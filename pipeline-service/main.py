from fastapi import FastAPI, HTTPException
from database import engine, SessionLocal, Base
from models.customer import Customer
from services.ingestion import fetch_all

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.post("/api/ingest")
def ingest():
    db = SessionLocal()
    data = fetch_all()
    count = 0

    for item in data:
        existing = db.query(Customer).filter_by(customer_id=item["customer_id"]).first()

        if existing:
            for k, v in item.items():
                setattr(existing, k, v)
        else:
            db.add(Customer(**item))

        count += 1

    db.commit()
    db.close()

    return {"status": "success", "records_processed": count}

@app.get("/api/customers")
def get_customers(page: int = 1, limit: int = 10):
    db = SessionLocal()

    query = db.query(Customer)
    total = query.count()

    data = query.offset((page-1)*limit).limit(limit).all()

    result = []
    for d in data:
        obj = d.__dict__
        obj.pop("_sa_instance_state", None)
        result.append(obj)

    db.close()

    return {"data": result, "total": total, "page": page, "limit": limit}

@app.get("/api/customers/{id}")
def get_customer(id: str):
    db = SessionLocal()

    c = db.query(Customer).filter_by(customer_id=id).first()
    db.close()

    if not c:
        raise HTTPException(status_code=404, detail="Not found")

    obj = c.__dict__
    obj.pop("_sa_instance_state", None)

    return obj