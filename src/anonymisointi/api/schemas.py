"""Pydantic request/response models."""

from __future__ import annotations

from pydantic import BaseModel, Field


class PseudonymizeRequest(BaseModel):
    text: str
    language: str = Field(default="fi", pattern="^(fi|en)$")
    threshold: float = Field(default=0.4, ge=0.1, le=1.0)
    deny_list: list[str] | None = None


class EntityRow(BaseModel):
    type: str
    original: str
    placeholder: str


class PseudonymizeResponse(BaseModel):
    pseudonymized_text: str
    entities: list[EntityRow]
    mapping: dict


class UploadResponse(BaseModel):
    text: str


class HealthResponse(BaseModel):
    status: str = "ok"
