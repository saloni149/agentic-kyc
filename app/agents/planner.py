from __future__ import annotations


class PlannerAgent:
    def run(self, intent: dict[str, object]) -> list[str]:
        plan = ["identity_verification", "banking_context"]
        if intent.get("intent") in {"account_recovery", "aml_investigation"}:
            plan.append("aml_investigation")
        plan.extend(["reflection", "communication"])
        return plan
