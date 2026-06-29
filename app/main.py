from __future__ import annotations

import argparse
import json

from app.services.workflow_service import WorkflowService


def main() -> None:
    parser = argparse.ArgumentParser(description="Run an Agentic KYC workflow demo.")
    parser.add_argument("message", help="Customer request text")
    parser.add_argument("--approve", action="store_true", help="Auto-approve if the workflow pauses for human review")
    args = parser.parse_args()

    service = WorkflowService()
    result = service.start(args.message)

    if result["status"] == "waiting_for_human" and args.approve:
        result = service.resume(result["case_id"], approved=True, reviewer="demo.officer")

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
