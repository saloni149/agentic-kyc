from __future__ import annotations

from app.tools.cbs_tool import CoreBankingTool


class BankingIntegrationAgent:
    def __init__(self, cbs_tool: CoreBankingTool | None = None) -> None:
        self.cbs_tool = cbs_tool or CoreBankingTool()

    def run(self, intent: dict[str, object]) -> dict[str, object]:
        account_number = intent.get("account_number")
        if not account_number:
            return {"found": False, "confidence": 0.1, "reason": "Account number missing"}
        return self.cbs_tool.get_customer(str(account_number))
