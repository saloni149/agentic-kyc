from __future__ import annotations

import unittest

from app.services.workflow_service import WorkflowService


class WorkflowTests(unittest.TestCase):
    def test_high_risk_account_recovery_pauses_for_human(self) -> None:
        service = WorkflowService()
        result = service.start(
            "My account is frozen. I am Rahul Kumar, Aadhaar 1234-5678-9012, account 00012345"
        )

        self.assertEqual(result["status"], "waiting_for_human")
        self.assertEqual(result["intent"]["intent"], "account_recovery")
        self.assertEqual(result["intent"]["customer_name"], "Rahul Kumar")
        self.assertTrue(result["identity"]["verified"])
        self.assertEqual(result["aml"]["risk_level"], "high")
        self.assertTrue(result["reflection"]["needs_human"])

    def test_resume_completes_case(self) -> None:
        service = WorkflowService()
        result = service.start(
            "My account is frozen. I am Rahul Kumar, Aadhaar 1234-5678-9012, account 00012345"
        )
        resumed = service.resume(result["case_id"], approved=True, reviewer="unit.test")

        self.assertEqual(resumed["status"], "completed")
        self.assertTrue(resumed["decision"]["approved"])
        self.assertEqual(resumed["communication"]["subject"], "Account request approved")


if __name__ == "__main__":
    unittest.main()
