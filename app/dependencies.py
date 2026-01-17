from app.config.db import SessionLocal
from openai import OpenAI
from app.config.settings import settings



client = OpenAI(
    base_url=settings.openai_base_url,
    api_key=settings.openai_api_key,
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()