from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any
from uuid import uuid4


class CaseStatus(str, Enum):
    CREATED = "created"
    PLANNING = "planning"
    RUNNING = "running"
    WAITING_FOR_HUMAN = "waiting_for_human"
    APPROVED = "approved"
    REJECTED = "rejected"
    COMPLETED = "completed"


class RiskLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


@dataclass
class AuditEvent:
    actor: str
    action: str
    details: dict[str, Any]
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())


@dataclass
class KycState:
    customer_message: str
    case_id: str = field(default_factory=lambda: str(uuid4()))
    status: CaseStatus = CaseStatus.CREATED
    intent: dict[str, Any] = field(default_factory=dict)
    plan: list[str] = field(default_factory=list)
    identity: dict[str, Any] = field(default_factory=dict)
    banking: dict[str, Any] = field(default_factory=dict)
    aml: dict[str, Any] = field(default_factory=dict)
    reflection: dict[str, Any] = field(default_factory=dict)
    communication: dict[str, Any] = field(default_factory=dict)
    decision: dict[str, Any] = field(default_factory=dict)
    missing_fields: list[str] = field(default_factory=list)
    audit_trail: list[AuditEvent] = field(default_factory=list)

    def audit(self, actor: str, action: str, **details: Any) -> None:
        self.audit_trail.append(AuditEvent(actor=actor, action=action, details=details))

    def to_dict(self) -> dict[str, Any]:
        return {
            "case_id": self.case_id,
            "status": self.status.value,
            "customer_message": self.customer_message,
            "intent": self.intent,
            "plan": self.plan,
            "identity": self.identity,
            "banking": self.banking,
            "aml": self.aml,
            "reflection": self.reflection,
            "communication": self.communication,
            "decision": self.decision,
            "missing_fields": self.missing_fields,
            "audit_trail": [
                {
                    "actor": event.actor,
                    "action": event.action,
                    "details": event.details,
                    "created_at": event.created_at,
                }
                for event in self.audit_trail
            ],
        }
