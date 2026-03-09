
from database import SessionLocal, engine
from models import Model
from schemas import ModelCreate
from database import Base

Base.metadata.create_all(bind=engine)

def register_model(model: ModelCreate):

    db = SessionLocal()

    existing = db.query(Model).filter(Model.name == model.name).first()

    if existing:
        existing.version = model.version
        existing.image = model.image
        existing.endpoint = model.endpoint
    else:
        db_model = Model(
            name=model.name,
            version=model.version,
            image=model.image,
            endpoint=model.endpoint
        )
        db.add(db_model)

    db.commit()
    db.close()

    return {"message": "model registered", "model": model.name}


def get_models():

    db = SessionLocal()

    models = db.query(Model).all()

    result = []

    for m in models:
        result.append({
            "name": m.name,
            "version": m.version,
            "image": m.image,
            "endpoint": m.endpoint
        })

    db.close()

    return result


def get_model(name):

    db = SessionLocal()

    m = db.query(Model).filter(Model.name == name).first()

    db.close()

    if not m:
        return None

    return {
        "name": m.name,
        "version": m.version,
        "image": m.image,
        "endpoint": m.endpoint
    }


def delete_model(name):

    db = SessionLocal()

    m = db.query(Model).filter(Model.name == name).first()

    if not m:
        db.close()
        return False

    db.delete(m)
    db.commit()
    db.close()

    return True
