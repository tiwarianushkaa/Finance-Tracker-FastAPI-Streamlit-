from fastapi import FastAPI
from app.core.database import Base, engine

from app.models import user_model, transaction_model

from app.routes.auth_routes import router as auth_router
from app.routes.transaction_routes import router as transaction_router

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(auth_router)
app.include_router(transaction_router)


@app.get("/")
def root():
    return {"message": "Finance API running"}