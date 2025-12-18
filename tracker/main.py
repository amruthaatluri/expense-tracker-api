from fastapi import FastAPI, Depends, HTTPException, status
from .database import engine, SessionLocal
from . import models
from sqlalchemy.orm import Session
from .hashing import Hash
from .routers import auth
app= FastAPI()


models.Base.metadata.create_all(bind=engine)
app.include_router(auth.router)

