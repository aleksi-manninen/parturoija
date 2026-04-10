"""API route handlers."""

from __future__ import annotations

from fastapi import APIRouter, UploadFile

from anonymisointi.api.schemas import (
    PseudonymizeRequest,
    PseudonymizeResponse,
    EntityRow,
    HealthResponse,
    UploadResponse,
)
from anonymisointi.pipeline import anonymize

router = APIRouter(prefix="/api")


@router.post("/pseudonymize", response_model=PseudonymizeResponse)
def pseudonymize_text(req: PseudonymizeRequest) -> PseudonymizeResponse:
    """Pseudonymize input text by replacing PII with consistent placeholders."""
    pseudonymized_text, mapping, _results = anonymize(
        text=req.text,
        language=req.language,
        threshold=req.threshold,
        deny_list=req.deny_list,
    )

    entities = [
        EntityRow(type=row["type"], original=row["original"], placeholder=row["placeholder"])
        for row in mapping.get_entity_table()
    ]

    mapping_data = {
        "version": 1,
        "entities": mapping._entities,
        "counters": mapping._counters,
    }

    return PseudonymizeResponse(
        pseudonymized_text=pseudonymized_text,
        entities=entities,
        mapping=mapping_data,
    )


@router.post("/upload", response_model=UploadResponse)
async def upload_file(file: UploadFile) -> UploadResponse:
    """Upload a text file and return its contents."""
    content = await file.read()
    text = content.decode("utf-8")
    return UploadResponse(text=text)


@router.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    """Health check endpoint."""
    return HealthResponse()
