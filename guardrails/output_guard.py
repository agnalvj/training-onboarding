"""Simple output checks required by the onboarding task."""

import re

_BLOCKED_WORDS = ("confidential", "password", "secret")


def check_output(text: str) -> tuple[bool, str]:
    """Return (allowed, reason); reject output containing a blocked word."""
    for word in _BLOCKED_WORDS:
        if re.search(rf"\b{re.escape(word)}\b", text, flags=re.IGNORECASE):
            return False, f"contains blocked word: {word}"
    return True, "ok"
