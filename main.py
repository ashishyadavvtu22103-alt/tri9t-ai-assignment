from fastapi import FastAPI

from database.database import Base, engine

import models

from api.document_api import router as document_router

app = FastAPI(
    title="Tri9T AI Assignment"
)

Base.metadata.create_all(bind=engine)

app.include_router(document_router)