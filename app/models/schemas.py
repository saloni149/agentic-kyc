from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class IntentOutput:
    intent: str
    aadhaar: str | None
    account_number: str | None
    customer_name: str | None
    confidence: float
    missing_fields: list[str]


@dataclass(frozen=True)
class HumanDecision:
    approved: bool
    reviewer: str
    notes: str = ""
