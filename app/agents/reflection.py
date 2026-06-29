from __future__ import annotations


class ReflectionAgent:
    def run(
        self,
        identity: dict[str, object],
        banking: dict[str, object],
        aml: dict[str, object],
    ) -> dict[str, object]:
        issues: list[str] = []
        confidence = 1.0

        if not identity.get("verified"):
            issues.append(str(identity.get("reason", "Identity verification failed")))
            confidence -= 0.35
        if not banking.get("found"):
            issues.append(str(banking.get("reason", "Customer not found in CBS")))
            confidence -= 0.35
        if aml.get("risk_level") == "high":
            issues.append("High AML risk requires manual review")
            confidence -= 0.25
        if identity.get("registered_name") and banking.get("customer_name"):
            if identity["registered_name"] != banking["customer_name"]:
                issues.append("Identity name and CBS name do not match")
                confidence -= 0.25

        confidence = round(max(0.0, confidence), 2)
        return {
            "confidence": confidence,
            "issues": issues,
            "needs_human": confidence < 0.8 or bool(issues),
        }
