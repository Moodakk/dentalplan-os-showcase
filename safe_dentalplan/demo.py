from __future__ import annotations

import json

from .composer import compose_draft_plan
from .contracts import ClinicalFinding


def build_demo_plan() -> dict:
    findings = [
        ClinicalFinding(
            label="caries_suspected",
            tooth_fdi="16",
            source_id="synthetic-opg-001",
            source_label="Synthetic panoramic image",
            confidence=0.72,
            location="image://synthetic-opg-001#0.42,0.33",
        ),
        ClinicalFinding(
            label="bone_loss_suspected",
            tooth_fdi="31",
            source_id="synthetic-opg-001",
            source_label="Synthetic panoramic image",
            confidence=0.64,
            location="image://synthetic-opg-001#0.53,0.67",
        ),
    ]
    return compose_draft_plan(findings).to_dict()


def main() -> None:
    print(json.dumps(build_demo_plan(), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
