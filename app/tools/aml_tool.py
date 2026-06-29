from __future__ import annotations


class AmlTool:
    def score(self, transactions: list[dict[str, object]], banking: dict[str, object]) -> int:
        score = 10
        for txn in transactions:
            if txn.get("merchant") == "cash_deposit":
                score += 25
            if txn.get("merchant") == "new_beneficiary":
                score += 25
            if int(txn.get("hour", 12)) < 5:
                score += 15
            if txn.get("geo") not in {"Mumbai", "Delhi", "Bengaluru", "Chennai", "Hyderabad"}:
                score += 20
            if int(txn.get("amount", 0)) >= 40000:
                score += 15
        if banking.get("freeze_status") == "frozen":
            score += 10
        return min(score, 100)

    def red_flags(self, transactions: list[dict[str, object]], banking: dict[str, object]) -> list[str]:
        flags: list[str] = []
        if any(txn.get("merchant") == "cash_deposit" for txn in transactions):
            flags.append("Recent cash deposits")
        if any(txn.get("merchant") == "new_beneficiary" for txn in transactions):
            flags.append("Transfer to new beneficiary")
        if any(int(txn.get("hour", 12)) < 5 for txn in transactions):
            flags.append("Night-time transaction activity")
        if any(txn.get("geo") not in {"Mumbai", "Delhi", "Bengaluru", "Chennai", "Hyderabad"} for txn in transactions):
            flags.append("Foreign or unusual geography")
        if banking.get("freeze_status") == "frozen":
            flags.append("Account currently frozen")
        return flags
