from __future__ import annotations

import pytest

from safe_dentalplan.composer import compose_draft_plan
from safe_dentalplan.contracts import ClinicalFinding, ReviewStatus
from safe_dentalplan.privacy import assert_public_safe, scrub_text


def test_composer_keeps_ai_output_unreviewed() -> None:
    plan = compose_draft_plan(
        [
            ClinicalFinding(
                label="caries_suspected",
                tooth_fdi="16",
                source_id="synthetic-source",
                source_label="Synthetic source",
                confidence=0.8,
            )
        ]
    )

    assert plan.ready_for_patient is False
    assert plan.items[0].review_status == ReviewStatus.AI_EXTRACTED
    assert plan.items[0].value["requires_clinician_confirmation"] is True
    assert plan.items[0].provenance.source_id == "synthetic-source"


def test_review_action_creates_audit_event() -> None:
    plan = compose_draft_plan(
        [
            ClinicalFinding(
                label="missing_tooth",
                tooth_fdi="36",
                source_id="synthetic-source",
                source_label="Synthetic source",
            )
        ]
    )

    reviewed, event = plan.items[0].mark_reviewed("clinician-demo", "Checked against chart")

    assert reviewed.review_status == ReviewStatus.CLINICIAN_REVIEWED
    assert event.action == "MARK_CLINICIAN_REVIEWED"
    assert event.previous_value["review_status"] == "AI_EXTRACTED"
    assert event.new_value["review_status"] == "CLINICIAN_REVIEWED"


def test_privacy_scrubber_redacts_obvious_identifiers() -> None:
    text = "Demo contact: demo@example.test, +0 000 000 0000, date 2000-01-01."

    scrubbed = scrub_text(text)

    assert "demo@example.test" not in scrubbed
    assert "000 000 0000" not in scrubbed
    assert "2000-01-01" not in scrubbed


def test_public_safety_guard_rejects_local_artifacts() -> None:
    with pytest.raises(ValueError):
        assert_public_safe(
            paths=["data/raw/clinical-cases/demo-case/image.dcm", "model.pt"],
            text_blocks=["safe synthetic text"],
        )


def test_public_safety_guard_accepts_synthetic_demo() -> None:
    assert_public_safe(
        paths=["showcase/claude-for-oss/safe_dentalplan/demo.py"],
        text_blocks=["Synthetic panoramic image"],
    )
