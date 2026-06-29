from __future__ import annotations


class CoreBankingTool:
    CUSTOMERS = {
        "00012345": {
            "found": True,
            "account_number": "00012345",
            "customer_name": "Rahul Kumar",
            "freeze_status": "frozen",
            "kyc_expiry": "2026-12-31",
            "last_login": "2026-06-28T19:24:00+05:30",
        },
        "00077777": {
            "found": True,
            "account_number": "00077777",
            "customer_name": "Ananya Rao",
            "freeze_status": "active",
            "kyc_expiry": "2025-08-31",
            "last_login": "2026-06-12T08:10:00+05:30",
        },
    }

    def get_customer(self, account_number: str) -> dict[str, object]:
        return self.CUSTOMERS.get(
            account_number,
            {"found": False, "account_number": account_number, "confidence": 0.1, "reason": "Account not found"},
        )
