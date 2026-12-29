from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
from .db import Base, engine
from .routers import router
from .services.knowledge import load_seed
from .db import SessionLocal

Base.metadata.create_all(bind=engine)
with SessionLocal() as db:
    load_seed(db)
app=FastAPI(title=settings.app_name,version="1.0.0",description="Alumnx AI career and program discovery copilot")
app.add_middleware(CORSMiddleware,allow_origins=[x.strip() for x in settings.allowed_origins.split(",")],allow_credentials=True,allow_methods=["*"],allow_headers=["*"])
app.include_router(router,prefix="/api")
@app.get("/")
def root(): return {"name":settings.app_name,"status":"running","docs":"/docs"}
