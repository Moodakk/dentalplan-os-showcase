from __future__ import annotations

import re
from pathlib import PureWindowsPath


FORBIDDEN_PUBLIC_PATH_PARTS = {
    ".env",
    "data/raw",
    "data/incoming",
    "clinical-cases",
    "data/processed",
    "runs",
}

FORBIDDEN_PUBLIC_SUFFIXES = {
    ".dcm",
    ".nii",
    ".nii.gz",
    ".stl",
    ".pt",
    ".onnx",
    ".sqlite",
    ".db",
}

_EMAIL_RE = re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.IGNORECASE)
_PHONE_RE = re.compile(r"(?<!\d)(?:\+?\d[\s().-]*){9,}\d(?!\d)")
_DOB_RE = re.compile(r"\b(?:19|20)\d{2}[-/.](?:0?[1-9]|1[0-2])[-/.](?:0?[1-9]|[12]\d|3[01])\b")
_LOCAL_WINDOWS_RE = re.compile(r"\b[A-Z]:\\(?:Users|Пациенты|Patients|Dental|Clinic)\\", re.IGNORECASE)


def scrub_text(text: str) -> str:
    """Remove obvious contact details from text intended for public examples."""

    scrubbed = _EMAIL_RE.sub("[redacted-email]", text)
    scrubbed = _PHONE_RE.sub("[redacted-phone]", scrubbed)
    scrubbed = _DOB_RE.sub("[redacted-date]", scrubbed)
    scrubbed = _LOCAL_WINDOWS_RE.sub(lambda _: "[redacted-local-path]/", scrubbed)
    return scrubbed


def looks_like_phi(text: str) -> bool:
    return scrub_text(text) != text


def is_forbidden_public_path(path: str) -> bool:
    normalized = path.replace("\\", "/").lower()
    suffix = PureWindowsPath(path).suffix.lower()
    if normalized.endswith(".nii.gz"):
        return True
    return any(part in normalized for part in FORBIDDEN_PUBLIC_PATH_PARTS) or suffix in FORBIDDEN_PUBLIC_SUFFIXES


def assert_public_safe(paths: list[str], text_blocks: list[str]) -> None:
    bad_paths = [path for path in paths if is_forbidden_public_path(path)]
    bad_text = [text for text in text_blocks if looks_like_phi(text)]
    if bad_paths or bad_text:
        raise ValueError(
            "public showcase contains forbidden local artifacts or obvious PHI/PII"
        )
