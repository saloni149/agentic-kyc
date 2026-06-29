from __future__ import annotations

from app.agents.aml import AmlInvestigationAgent
from app.agents.banking import BankingIntegrationAgent
from app.agents.communication import CommunicationAgent
from app.agents.identity import IdentityVerificationAgent
from app.agents.intent import IntentRouterAgent
from app.agents.planner import PlannerAgent
from app.agents.reflection import ReflectionAgent
from app.database.memory_store import MemoryStore
from app.models.schemas import HumanDecision
from app.models.state import CaseStatus, KycState


class KycGraph:
    def __init__(self, store: MemoryStore) -> None:
        self.store = store
        self.intent_router = IntentRouterAgent()
        self.planner = PlannerAgent()
        self.identity_agent = IdentityVerificationAgent()
        self.banking_agent = BankingIntegrationAgent()
        self.aml_agent = AmlInvestigationAgent()
        self.reflection_agent = ReflectionAgent()
        self.communication_agent = CommunicationAgent()

    def start(self, customer_message: str) -> KycState:
        state = KycState(customer_message=customer_message)
        state.audit("supervisor", "case_created")

        intent = self.intent_router.run(customer_message)
        state.intent = {
            "intent": intent.intent,
            "aadhaar": intent.aadhaar,
            "account_number": intent.account_number,
            "customer_name": intent.customer_name,
            "confidence": intent.confidence,
        }
        state.missing_fields = intent.missing_fields
        state.audit("intent_router", "intent_extracted", **state.intent)

        state.status = CaseStatus.PLANNING
        state.plan = self.planner.run(state.intent)
        state.audit("planner", "plan_created", steps=state.plan)

        return self._run_until_interrupt_or_done(state)

    def resume(self, case_id: str, decision: HumanDecision) -> KycState:
        state = self.store.get(case_id)
        if state.status != CaseStatus.WAITING_FOR_HUMAN:
            raise ValueError(f"Case {case_id} is not waiting for human review")

        state.audit(
            "human_reviewer",
            "review_submitted",
            approved=decision.approved,
            reviewer=decision.reviewer,
            notes=decision.notes,
        )
        state.decision = {
            "approved": decision.approved,
            "reviewer": decision.reviewer,
            "notes": decision.notes,
        }
        state.status = CaseStatus.APPROVED if decision.approved else CaseStatus.REJECTED
        state.communication = self.communication_agent.run(state.to_dict())
        state.status = CaseStatus.COMPLETED
        state.audit("communication_agent", "customer_message_drafted", **state.communication)
        self.store.save(state)
        return state

    def _run_until_interrupt_or_done(self, state: KycState) -> KycState:
        state.status = CaseStatus.RUNNING

        state.identity = self.identity_agent.run(state.intent)
        state.audit("identity_agent", "identity_checked", **state.identity)

        state.banking = self.banking_agent.run(state.intent)
        state.audit("banking_agent", "banking_context_loaded", **state.banking)

        if "aml_investigation" in state.plan:
            state.aml = self.aml_agent.run(state.banking)
            state.audit("aml_agent", "aml_investigation_completed", **state.aml)
        else:
            state.aml = {"risk_score": 0, "risk_level": "low", "red_flags": []}

        state.reflection = self.reflection_agent.run(state.identity, state.banking, state.aml)
        state.audit("reflection_agent", "evidence_reflected", **state.reflection)

        if state.reflection["needs_human"]:
            state.status = CaseStatus.WAITING_FOR_HUMAN
            state.audit("supervisor", "human_review_requested")
            self.store.save(state)
            return state

        state.decision = {"approved": True, "reviewer": "auto_decision", "notes": "Confidence threshold met"}
        state.communication = self.communication_agent.run(state.to_dict())
        state.audit("communication_agent", "customer_message_drafted", **state.communication)
        state.status = CaseStatus.COMPLETED
        self.store.save(state)
        return state
