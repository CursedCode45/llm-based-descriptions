from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi import APIRouter
from app.routes import health
from app.routes import llm
from app.config.db import Base, engine


api_router = APIRouter()
app = FastAPI(
    title="Product Descriptions LLM API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)
api_router.include_router(health.router)
api_router.include_router(llm.router)

app = FastAPI()
app.include_router(api_router, prefix="")
