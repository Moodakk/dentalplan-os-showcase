from __future__ import annotations

from datetime import datetime
from typing import Any

from .contracts import ClinicalFinding, DraftPlan, PlanItem, ReviewStatus, new_id, utc_now


_DRAFT_ACTIONS: dict[str, tuple[str, str]] = {
    "caries_suspected": ("diagnostic_review", "Review suspected caries and confirm treatment need"),
    "bone_loss_suspected": ("periodontal_review", "Review periodontal status and charting"),
    "missing_tooth": ("rehabilitation_option", "Discuss prosthetic or implant options after exam"),
    "periapical_radiolucency_suspected": (
        "endo_review",
        "Review periapical finding and consider endodontic assessment",
    ),
}


def _draft_value(finding: ClinicalFinding, action_code: str) -> dict[str, Any]:
    return {
        "finding_label": finding.label,
        "tooth_fdi": finding.tooth_fdi,
        "action_code": action_code,
        "requires_clinician_confirmation": True,
        "not_medical_advice": True,
    }


def compose_draft_plan(
    findings: list[ClinicalFinding],
    *,
    case_label: str = "synthetic-demo-case",
    now: datetime | None = None,
) -> DraftPlan:
    """Compose a deterministic draft plan from synthetic findings.

    This intentionally does not diagnose. It maps known finding labels to
    review tasks and keeps every item in AI_EXTRACTED status.
    """

    timestamp = now or utc_now()
    items: list[PlanItem] = []

    for finding in findings:
        action_code, label = _DRAFT_ACTIONS.get(
            finding.label,
            ("clinician_review", "Review finding and decide whether it is clinically relevant"),
        )
        items.append(
            PlanItem(
                id=new_id("item"),
                category=action_code,
                label=label,
                value=_draft_value(finding, action_code),
                review_status=ReviewStatus.AI_EXTRACTED,
                provenance=finding.to_provenance(timestamp),
            )
        )

    return DraftPlan(
        id=new_id("plan"),
        title=f"Draft treatment-planning review queue - {case_label}",
        items=items,
        created_at=timestamp,
        updated_at=timestamp,
    )
