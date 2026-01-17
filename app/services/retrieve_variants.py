from fastapi import Depends
from app.models.schemas.llm import ResponseRetrieve, Variant, Summary
from app.dependencies import get_db
from sqlalchemy.orm import Session
from app.models.db.llm import RequestModel
from app.exceptions.base import NotFoundError


def get_variants(request_id: int, db: Session=Depends(get_db)) -> ResponseRetrieve:
    request = db.get(RequestModel, request_id)
    if not request:
        raise NotFoundError('Request not found')

    variants_formated = [Variant(
        id=f"var-{x.id}",
        text=x.text,
        status=x.status,
        rejection_reason=x.rejection_reason
    ) for x in request.variants]

    summary_formated = Summary(
        total=request.summary_total,
        passed=request.summary_passed,
        failed=request.summary_failed,
    )

    return ResponseRetrieve(
        request_id=f'req-{request.id}',
        topic=request.topic,

        variants=variants_formated,
        summary=summary_formated,

        context=request.context,
        tone=request.tone,
        num_variants=request.num_variants,

        created_at=request.created_at,
        generated_at=request.generated_at,
        raw_output=request.raw_output,

    )