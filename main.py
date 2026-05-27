from fastapi import FastAPI

from database import engine
from models import Base

from routers.contacts import router as contacts_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Contacts API")

app.include_router(contacts_router)


@app.get("/")
def root():
    return {"message": "Contacts API is running"}
