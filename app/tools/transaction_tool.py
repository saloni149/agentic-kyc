from __future__ import annotations


class TransactionTool:
    def get_last_transactions(self, account_number: str) -> list[dict[str, object]]:
        if account_number == "00012345":
            return [
                {"amount": 25000, "merchant": "cash_deposit", "geo": "Delhi", "hour": 23, "channel": "branch"},
                {"amount": 45000, "merchant": "new_beneficiary", "geo": "Dubai", "hour": 1, "channel": "imps"},
                {"amount": 12000, "merchant": "upi_transfer", "geo": "Delhi", "hour": 14, "channel": "upi"},
            ]
        return [
            {"amount": 1400, "merchant": "grocery", "geo": "Mumbai", "hour": 18, "channel": "upi"},
            {"amount": 2200, "merchant": "utility", "geo": "Mumbai", "hour": 10, "channel": "netbanking"},
        ]
