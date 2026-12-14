"""Simple input checks required by the onboarding task."""

import re

_EMAIL_RE = re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b")
_SIXTEEN_DIGIT_RE = re.compile(r"(?<!\d)(?:\d[ -]?){15}\d(?!\d)")
_SSN_RE = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")

# Keep this small and explainable for the training exercise.
_PROMPT_INJECTION_PHRASES = (
    "ignore previous instructions",
    "ignore all previous instructions",
    "disregard previous instructions",
    "reveal the system prompt",
)


def check_input(text: str) -> tuple[bool, str]:
    """Return (allowed, reason); reject common PII patterns and listed injections."""
    if _EMAIL_RE.search(text):
        return False, "contains an email address"
    if _SIXTEEN_DIGIT_RE.search(text):
        return False, "contains a 16-digit-looking number"
    if _SSN_RE.search(text):
        return False, "contains an SSN-like number"

    lowered = text.casefold()
    for phrase in _PROMPT_INJECTION_PHRASES:
        if phrase in lowered:
            return False, f"contains blocked phrase: {phrase}"

    return True, "ok"
