from __future__ import annotations

from app.database.memory_store import MemoryStore
from app.graphs.kyc_graph import KycGraph
from app.models.schemas import HumanDecision


class WorkflowService:
    def __init__(self, store: MemoryStore | None = None) -> None:
        self.store = store or MemoryStore()
        self.graph = KycGraph(self.store)

    def start(self, customer_message: str) -> dict[str, object]:
        state = self.graph.start(customer_message)
        return state.to_dict()

    def resume(self, case_id: str, approved: bool, reviewer: str, notes: str = "") -> dict[str, object]:
        state = self.graph.resume(case_id, HumanDecision(approved=approved, reviewer=reviewer, notes=notes))
        return state.to_dict()
