from __future__ import annotations

import re

from app.models.schemas import IntentOutput


class IntentRouterAgent:
    """Classifies requests and extracts routing fields.

    The extraction is deterministic for the local demo. In production this class
    should call an LLM with structured JSON output and validation.
    """

    ACCOUNT_RE = re.compile(r"\b(?:account|acct)\D*(\d{6,18})\b", re.IGNORECASE)
    AADHAAR_RE = re.compile(r"\b(\d{4}[- ]?\d{4}[- ]?\d{4})\b")
    NAME_RE = re.compile(
        r"\b(?:i am|i'm|name is|this is)\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+){0,2})",
        re.IGNORECASE,
    )

    def run(self, message: str) -> IntentOutput:
        lowered = message.lower()
        if any(term in lowered for term in ("frozen", "locked", "recover", "recovery")):
            intent = "account_recovery"
        elif any(term in lowered for term in ("kyc", "verify", "verification")):
            intent = "kyc_verification"
        elif any(term in lowered for term in ("aml", "suspicious", "fraud")):
            intent = "aml_investigation"
        else:
            intent = "general_banking_request"

        aadhaar = self._first(self.AADHAAR_RE, message)
        account_number = self._first(self.ACCOUNT_RE, message)
        customer_name = self._first(self.NAME_RE, message)

        missing = [
            field
            for field, value in {
                "aadhaar": aadhaar,
                "account_number": account_number,
                "customer_name": customer_name,
            }.items()
            if value is None
        ]
        confidence = max(0.35, 0.98 - (0.18 * len(missing)))
        return IntentOutput(intent, aadhaar, account_number, customer_name, round(confidence, 2), missing)

    @staticmethod
    def _first(pattern: re.Pattern[str], text: str) -> str | None:
        match = pattern.search(text)
        if not match:
            return None
        return match.group(1).strip().title()
