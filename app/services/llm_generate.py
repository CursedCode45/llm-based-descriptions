from sqlalchemy.orm.session import Session
from app.pipeline.llm.validator import validate
from app.pipeline.llm.generator import generate
from app.models.schemas.llm import RequestGenerate, ResponseGenerate, Variant
from app.models.db.llm import VariantModel, RequestModel


def generate_llm_description(generate_request: RequestGenerate, db: Session) -> ResponseGenerate:
    try:
        generated = generate(generate_request)
        validated = validate(generated, generate_request.topic)


        request_to_add = RequestModel(
                topic=generate_request.topic,
                summary_total=validated.summary.total,
                summary_passed=validated.summary.passed,
                summary_failed=validated.summary.failed,
                raw_output="\n".join([x for x in generated.sentences]),
                context=generate_request.context,
                tone=generate_request.tone,
                num_variants=generate_request.num_variants,
                generated_at=generated.generated_at,
            )
        db.add(request_to_add)
        db.commit()
        db.refresh(request_to_add)
        added_request_id = request_to_add.id

        variants_to_add = []
        for validated_output in validated.validated_output:
            text = validated_output.text
            status = validated_output.status
            rejection_reason = validated_output.rejection_reason
            variants_to_add.append(VariantModel(
                text=text,
                status=status,
                rejection_reason=rejection_reason,
                request_id=added_request_id,
            ))
        db.add_all(variants_to_add)
        db.commit()


        variants_to_return = []
        for variant_added in variants_to_add:
            db.refresh(variant_added)
            variants_to_return.append(Variant(
                id=f'var-{variant_added.id}',
                text=variant_added.text,
                status=variant_added.status,
                rejection_reason=variant_added.rejection_reason,
            ))


        return ResponseGenerate(
            request_id=f'req-{added_request_id}',
            topic = generate_request.topic,
            variants = variants_to_return,
            summary = validated.summary,
            generated_at=generated.generated_at,
        )
    except Exception as e:
        raise e
