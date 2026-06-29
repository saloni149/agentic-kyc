from __future__ import annotations

from app.models.state import RiskLevel
from app.tools.aml_tool import AmlTool
from app.tools.transaction_tool import TransactionTool


class AmlInvestigationAgent:
    def __init__(
        self,
        transaction_tool: TransactionTool | None = None,
        aml_tool: AmlTool | None = None,
    ) -> None:
        self.transaction_tool = transaction_tool or TransactionTool()
        self.aml_tool = aml_tool or AmlTool()

    def run(self, banking: dict[str, object]) -> dict[str, object]:
        account_number = str(banking.get("account_number", "unknown"))
        transactions = self.transaction_tool.get_last_transactions(account_number)
        score = self.aml_tool.score(transactions, banking)
        risk = RiskLevel.HIGH if score >= 80 else RiskLevel.MEDIUM if score >= 45 else RiskLevel.LOW
        return {
            "risk_score": score,
            "risk_level": risk.value,
            "transactions_reviewed": len(transactions),
            "red_flags": self.aml_tool.red_flags(transactions, banking),
        }
