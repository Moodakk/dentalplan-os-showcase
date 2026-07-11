# DentalPlan OS - public-safe OSS showcase

This directory is a redacted, standalone slice of DentalPlan OS for public
review. It contains no patient records, clinic exports, raw images, model
weights, dataset manifests, local paths, secrets, or generated clinical
artifacts.

DentalPlan OS is a safety-first workflow platform for dental treatment
planning. The product direction is:

```text
clinical image or note
  -> structured finding with provenance
  -> draft plan item marked AI_EXTRACTED
  -> clinician review / rejection
  -> audit event
  -> reviewed treatment-planning workspace
```

The code here demonstrates the core contract, not a diagnosis engine. Every
AI-derived item remains unverified until a clinician explicitly reviews it.

## What is included

- `safe_dentalplan/contracts.py` - typed domain objects for review state,
  provenance, plan items, and audit events.
- `safe_dentalplan/composer.py` - deterministic draft composer from synthetic
  findings to unreviewed treatment-plan items.
- `safe_dentalplan/privacy.py` - public-release guardrails for obvious PHI/PII
  and forbidden local artifacts.
- `safe_dentalplan/demo.py` - runnable synthetic demo that prints a draft plan
  JSON payload.
- `tests/test_showcase.py` - safety-focused tests for review states,
  provenance, audit behavior, and public-safety checks.
- `CLAUDE_FOR_OSS_FORM.md` - ready-to-paste application text.

## Run

From this directory:

```powershell
python -m safe_dentalplan.demo
python -m pytest
```

The package has no network calls and does not require external AI APIs.

## Public-release checklist

- No real patient names, dates of birth, addresses, phones, emails, record IDs,
  DICOM metadata, or clinical images.
- No `data/raw`, `data/incoming`, `data/processed`, model weights, training
  logs, `.env`, or local absolute paths.
- No claims of clinical validation.
- All AI-generated clinical content is labeled as `AI_EXTRACTED`.
- Clinician actions create reversible audit events.

## Suggested public repo description

> Public-safe showcase of DentalPlan OS: a safety-first dental workflow system
> for treatment-plan normalization, provenance, clinician review, and auditable
> AI-assisted draft planning. Demo only; not medical advice.
