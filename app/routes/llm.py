from fastapi import APIRouter, Depends, HTTPException
from app.models.schemas.llm import ResponseGenerate, RequestGenerate, ResponseRetrieve
from app.dependencies import get_db
from sqlalchemy.orm import Session
from app.services.llm_generate import generate_llm_description
from app.services.retrieve_variants import get_variants


router = APIRouter(tags=["llm"])


@router.post(
    path="/generate",
    response_model=ResponseGenerate,
    summary="LLM Generated short sentences about a given topic"
)
def generate_variants(generate_request: RequestGenerate, db: Session = Depends(get_db)) -> ResponseGenerate:
    try:
        return generate_llm_description(generate_request, db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get(
    path="/requests/{request_id}",
    response_model=ResponseRetrieve,
    summary="Retrieve LLM generated sentences"
)
def retrieve_variants(request_id: int, db: Session=Depends(get_db)) -> ResponseRetrieve:
    try:
        if request_id <= 0:
            raise HTTPException(status_code=404, detail="Request ID is invalid")
        return get_variants(request_id, db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
