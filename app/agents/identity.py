from __future__ import annotations

from app.tools.aadhaar_tool import AadhaarTool


class IdentityVerificationAgent:
    def __init__(self, aadhaar_tool: AadhaarTool | None = None) -> None:
        self.aadhaar_tool = aadhaar_tool or AadhaarTool()

    def run(self, intent: dict[str, object]) -> dict[str, object]:
        aadhaar = intent.get("aadhaar")
        name = intent.get("customer_name")
        if not aadhaar:
            return {"verified": False, "confidence": 0.2, "reason": "Aadhaar missing"}
        result = self.aadhaar_tool.verify(str(aadhaar), str(name or ""))
        return result
