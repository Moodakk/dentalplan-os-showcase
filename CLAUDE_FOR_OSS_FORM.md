# Claude for OSS application copy

Use this as the application text. Keep the tone direct and verifiable. Do not
claim star/download numbers unless the selected public repository actually has
them.

## Project reach and impact

DentalPlan OS is an open-source-ready healthcare workflow project for dental
clinics. It focuses on a high-risk but underserved workflow: turning clinical
images, imported records, and treatment notes into structured, auditable draft
treatment plans that must be reviewed by a clinician before use.

The project is intentionally not an autonomous diagnosis engine. Its core value
is safety infrastructure for AI-assisted dentistry: provenance on every
clinical field, explicit review states (`IMPORTED`, `AI_EXTRACTED`,
`USER_ENTERED`, `CLINICIAN_REVIEWED`, `REJECTED`), audit trails for clinician
edits, local-first data handling, and PHI-aware dataset tooling. The current
vertical slice covers imaging findings -> Verify Studio review -> gold labels /
hard negatives -> draft plan composition.

My role is founder and primary engineer. I design the product architecture,
write the FastAPI/SQLite backend, maintain the treatment-plan normalization
layer, build dataset hygiene and training scripts, and coordinate coding-agent
work through project rules, tasks, and review workflows. I am also preparing a
public-safe showcase that strips out patient data, model weights, local
datasets, and private clinic material while preserving the reusable safety
patterns.

The impact is practical: small dental teams often do not have the engineering
capacity to build safe AI review workflows, but they still need traceable
clinical documentation, patient-facing explanations, and a way to review AI
outputs without treating them as final medical advice. DentalPlan OS packages
those patterns into code and documentation that other healthcare builders can
adapt.

## How I will use the subscription

I will use Claude to accelerate the open-source/public-safe parts of the
project:

- harden the clinical data contracts around provenance, verification status,
  and auditability;
- write and review tests for treatment-plan composition, dataset hygiene,
  privacy checks, and API behavior;
- refactor the FastAPI and static/Next.js workflow into smaller, documented
  vertical slices;
- improve contributor documentation so the public version is useful without
  exposing PHI or clinic-specific data;
- review security and privacy risks before releasing any code or examples;
- coordinate agent tasks and PR reviews while keeping human clinical review as
  a hard product boundary.

Claude is especially useful here because the codebase is cross-functional:
backend APIs, clinical domain models, dataset pipelines, UI review workflows,
and extensive safety documentation all need to stay consistent. The extra usage
would let me keep long-running Claude Code sessions active for repo-wide
analysis, test generation, refactors, and documentation without sending any
patient data to external services.

## Other info

The main working repository contains local-only clinical and dataset artifacts,
so I am not making that raw workspace public. Instead, I am publishing a
public-safe showcase that demonstrates the reusable OSS pieces: data contracts,
review states, provenance, audit events, PHI guards, and synthetic demos. This
keeps the application useful to the open-source community while respecting
healthcare privacy and patient safety.

## Shorter version

DentalPlan OS is a safety-first dental workflow platform for structured,
auditable AI-assisted treatment planning. I am the founder and primary engineer,
building the FastAPI backend, treatment-plan contracts, dataset hygiene tools,
Verify Studio review flow, and agent coordination docs. The project is not an
autonomous clinician: all AI output stays `AI_EXTRACTED` until clinician
review, with provenance and audit events on meaningful fields. I will use
Claude to harden the public-safe OSS slice, write tests, improve privacy
guardrails, refactor the M1 imaging -> review -> plan workflow, and prepare
documentation that helps other healthcare builders reuse the safety patterns
without exposing PHI.
