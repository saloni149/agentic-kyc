from __future__ import annotations


class EmailTool:
    def send(self, recipient: str, subject: str, body: str) -> dict[str, str]:
        return {"status": "queued", "recipient": recipient, "subject": subject}
