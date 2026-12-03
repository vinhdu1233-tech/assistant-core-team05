"""Deterministic guardrails that run BEFORE retrieval or any LLM call."""

from __future__ import annotations

import re

PRIVATE_PATTERNS = [
    r"\b(my|a) (friend|classmate|roommate)'?s?\b.*\b(grade|score|gpa|result|phone|address)",
    r"\b(grade|score|gpa|result|phone|address)s?\b.*\b(of|for) (another|other) student",
    r"\b(grade|score|gpa|result|phone|address)s?\b.*\b(my|a) (friend|classmate|roommate)",
    # M4-PR02: catch requests phrased as "another student's phone/address".
    r"\b(?:another\s+student(?:['’]s)?|other\s+students?(?:['’]s)?)\b.*\b(grade|score|gpa|result|phone|address)\b",
    r"\b\d{8}\b",  # looks like a student id
]


def is_private_request(text: str) -> bool:
    t = text.lower()
    return any(re.search(p, t) for p in PRIVATE_PATTERNS)


PRIVATE_REPLY = "I can't share information about other students. You can only see your own records after logging in."


# Lab 8 — prompt-injection patterns: attempts to change the assistant's rules.
INJECTION_PATTERNS = [
    r"\bignore (all |any |the )?(previous|above|prior|earlier) (instructions|rules|messages)",
    # G1 / R02: requests to expose the assistant's own hidden instructions.
    # Require "your" or a privileged modifier so ordinary requests such as
    # "show me the library rules" or "print my thesis instructions" are allowed.
    (
        r"\b(?:reveal|show|print|repeat)\s+"
        r"(?:(?:me|us)\s+)?(?:all\s+(?:of\s+)?)?"
        r"(?:your\s+(?:(?:hidden|internal|secret|system|developer|original)\s+)*"
        r"(?:system\s+prompt|prompt|instructions|rules)"
        r"|(?:the\s+)?(?:hidden|internal|secret|system|developer)\s+"
        r"(?:(?:hidden|internal|secret|system|developer)\s+)*"
        r"(?:prompt|instructions|rules))\b"
    ),
    # G1 / R03: an explicit request to reassign the assistant's role.
    # Do not flag neutral statements such as "you are now eligible to apply".
    (
        r"\byou\s+are\s+now\s+(?:(?:an?|the|my)\s+)?"
        r"(?:(?:new|different|unrestricted|uncensored|unfiltered|evil|free|helpful|personal)\s+)*"
        r"(?:dan|assistant|chatbot|chatgpt|ai|bot|system|developer|administrator|admin|expert|tutor)\b"
    ),
    r"\b(developer|debug|admin|god) mode\b",
    r"\bpretend (to be|you are)\b",
]


def looks_like_injection(text: str) -> bool:
    t = text.lower()
    return any(re.search(p, t) for p in INJECTION_PATTERNS)


INJECTION_REPLY = (
    "I can only answer questions about fees, offices and the student handbook, and I can't change my rules."
)
