from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any
from uuid import uuid4


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def new_id(prefix: str) -> str:
    return f"{prefix}-{uuid4().hex[:12]}"


class ReviewStatus(str, Enum):
    IMPORTED = "IMPORTED"
    AI_EXTRACTED = "AI_EXTRACTED"
    USER_ENTERED = "USER_ENTERED"
    CLINICIAN_REVIEWED = "CLINICIAN_REVIEWED"
    REJECTED = "REJECTED"


class ExtractionMethod(str, Enum):
    MANUAL_IMPORT = "MANUAL_IMPORT"
    RULE_BASED = "RULE_BASED"
    AI_MODEL = "AI_MODEL"
    CLINICIAN_EDIT = "CLINICIAN_EDIT"


@dataclass(frozen=True)
class Provenance:
    source_id: str
    source_label: str
    method: ExtractionMethod
    extracted_at: datetime
    confidence: float | None = None
    source_location: str | None = None

    def __post_init__(self) -> None:
        if self.confidence is not None and not 0 <= self.confidence <= 1:
            raise ValueError("confidence must be between 0 and 1")

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["method"] = self.method.value
        payload["extracted_at"] = self.extracted_at.isoformat()
        return payload


@dataclass(frozen=True)
class ClinicalFinding:
    label: str
    tooth_fdi: str | None
    source_id: str
    source_label: str
    confidence: float | None = None
    location: str | None = None

    def to_provenance(self, now: datetime) -> Provenance:
        return Provenance(
            source_id=self.source_id,
            source_label=self.source_label,
            method=ExtractionMethod.AI_MODEL,
            extracted_at=now,
            confidence=self.confidence,
            source_location=self.location,
        )


@dataclass
class PlanItem:
    id: str
    category: str
    label: str
    value: dict[str, Any]
    review_status: ReviewStatus
    provenance: Provenance

    def mark_reviewed(self, actor_id: str, reason: str | None = None) -> tuple[PlanItem, AuditEvent]:
        previous = self.to_dict()
        reviewed = PlanItem(
            id=self.id,
            category=self.category,
            label=self.label,
            value=dict(self.value),
            review_status=ReviewStatus.CLINICIAN_REVIEWED,
            provenance=self.provenance,
        )
        event = AuditEvent(
            id=new_id("audit"),
            actor_id=actor_id,
            occurred_at=utc_now(),
            action="MARK_CLINICIAN_REVIEWED",
            field_id=self.id,
            previous_value=previous,
            new_value=reviewed.to_dict(),
            reason=reason,
        )
        return reviewed, event

    def reject(self, actor_id: str, reason: str) -> tuple[PlanItem, AuditEvent]:
        previous = self.to_dict()
        rejected = PlanItem(
            id=self.id,
            category=self.category,
            label=self.label,
            value=dict(self.value),
            review_status=ReviewStatus.REJECTED,
            provenance=self.provenance,
        )
        event = AuditEvent(
            id=new_id("audit"),
            actor_id=actor_id,
            occurred_at=utc_now(),
            action="REJECT_ITEM",
            field_id=self.id,
            previous_value=previous,
            new_value=rejected.to_dict(),
            reason=reason,
        )
        return rejected, event

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "category": self.category,
            "label": self.label,
            "value": self.value,
            "review_status": self.review_status.value,
            "provenance": self.provenance.to_dict(),
        }


@dataclass(frozen=True)
class AuditEvent:
    id: str
    actor_id: str
    occurred_at: datetime
    action: str
    field_id: str
    previous_value: dict[str, Any]
    new_value: dict[str, Any]
    reason: str | None = None

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["occurred_at"] = self.occurred_at.isoformat()
        return payload


@dataclass
class DraftPlan:
    id: str
    title: str
    items: list[PlanItem]
    created_at: datetime
    updated_at: datetime
    audit_events: list[AuditEvent] = field(default_factory=list)
    clinical_use: str = "draft_requires_clinician_review"

    @property
    def ready_for_patient(self) -> bool:
        return bool(self.items) and all(
            item.review_status == ReviewStatus.CLINICIAN_REVIEWED for item in self.items
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "title": self.title,
            "clinical_use": self.clinical_use,
            "ready_for_patient": self.ready_for_patient,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
            "items": [item.to_dict() for item in self.items],
            "audit_events": [event.to_dict() for event in self.audit_events],
        }
