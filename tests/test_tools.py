from __future__ import annotations

import unittest

from app.tools.aadhaar_tool import AadhaarTool
from app.tools.aml_tool import AmlTool


class ToolTests(unittest.TestCase):
    def test_aadhaar_verifies_known_customer(self) -> None:
        result = AadhaarTool().verify("1234-5678-9012", "Rahul Kumar")

        self.assertTrue(result["verified"])
        self.assertEqual(result["registered_name"], "Rahul Kumar")

    def test_aml_flags_unusual_activity(self) -> None:
        transactions = [
            {"amount": 50000, "merchant": "new_beneficiary", "geo": "Dubai", "hour": 1},
        ]
        tool = AmlTool()

        self.assertGreaterEqual(tool.score(transactions, {"freeze_status": "frozen"}), 80)
        self.assertIn("Foreign or unusual geography", tool.red_flags(transactions, {}))


if __name__ == "__main__":
    unittest.main()
