from __future__ import annotations

from datetime import datetime, timezone
from enum import StrEnum
from pydantic import BaseModel, ConfigDict, Field


class SupportLabel(StrEnum):
    SUPPORTED = "supported"
    PARTIALLY_SUPPORTED = "partially_supported"
    UNSUPPORTED = "unsupported"
    CONTRADICTED = "contradicted"


class TraceEvent(BaseModel):
    model_config = ConfigDict(extra="forbid")

    step_index: int = Field(ge=0)
    action: str = Field(min_length=1)
    observation: str | None = None
    error: str | None = None
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class ClaimAssessment(BaseModel):
    model_config = ConfigDict(extra="forbid")

    claim: str = Field(min_length=1)
    support: SupportLabel | None = None
    correct: bool | None = None
    evidence_ids: list[str] = Field(default_factory=list)


class BenchmarkTask(BaseModel):
    model_config = ConfigDict(extra="forbid")

    task_id: str = Field(min_length=1)
    prompt: str = Field(min_length=1)
    reference_answer: str | None = None
    evidence_corpus_id: str | None = None


class AgentRun(BaseModel):
    model_config = ConfigDict(extra="forbid")

    task_id: str
    succeeded: bool
    claims: list[ClaimAssessment] = Field(default_factory=list)
    trace: list[TraceEvent] = Field(default_factory=list)
    final_answer: str | None = None
