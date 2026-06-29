from __future__ import annotations


class CommunicationAgent:
    def run(self, state: dict[str, object]) -> dict[str, str]:
        intent = state.get("intent", {})
        reflection = state.get("reflection", {})
        name = "Customer"
        if isinstance(intent, dict) and intent.get("customer_name"):
            name = str(intent["customer_name"])

        decision = state.get("decision", {})
        if isinstance(decision, dict) and decision.get("approved") is True:
            subject = "Account request approved"
            body = (
                f"Dear {name},\n\n"
                "Your request has been reviewed and approved. The required account action is now complete.\n\n"
                "Thank you."
            )
        elif isinstance(decision, dict) and decision.get("approved") is False:
            subject = "Account request requires additional action"
            body = (
                f"Dear {name},\n\n"
                "Your request could not be completed after review. Please provide the requested documents or contact support "
                "for the next step.\n\n"
                "Estimated review after resubmission: 1 business day."
            )
        elif reflection.get("needs_human"):
            subject = "Account request under review"
            body = (
                f"Dear {name},\n\n"
                "Your request needs additional review before we can complete it. "
                "A banking operations officer will review the evidence and respond with the next action.\n\n"
                "Estimated review: 1 business day."
            )
        else:
            subject = "Account request completed"
            body = (
                f"Dear {name},\n\n"
                "Your request has been verified and completed successfully.\n\n"
                "Thank you."
            )
        return {"subject": subject, "body": body}
