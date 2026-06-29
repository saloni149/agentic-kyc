from __future__ import annotations


class AadhaarTool:
    RECORDS = {
        "123456789012": {"registered_name": "Rahul Kumar", "dob": "1992-04-12"},
        "999988887777": {"registered_name": "Ananya Rao", "dob": "1988-09-22"},
    }

    def verify(self, aadhaar: str, claimed_name: str) -> dict[str, object]:
        normalized = aadhaar.replace("-", "").replace(" ", "")
        record = self.RECORDS.get(normalized)
        if not record:
            return {"verified": False, "confidence": 0.25, "reason": "Aadhaar record not found"}
        name_match = record["registered_name"].lower() == claimed_name.lower()
        return {
            "verified": name_match,
            "confidence": 0.97 if name_match else 0.58,
            "registered_name": record["registered_name"],
            "reason": "Verified" if name_match else "Name mismatch against Aadhaar",
        }
