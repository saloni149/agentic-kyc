from __future__ import annotations

from copy import deepcopy

from app.models.state import KycState


class MemoryStore:
    def __init__(self) -> None:
        self._states: dict[str, KycState] = {}

    def save(self, state: KycState) -> None:
        self._states[state.case_id] = deepcopy(state)

    def get(self, case_id: str) -> KycState:
        if case_id not in self._states:
            raise KeyError(f"Unknown case_id: {case_id}")
        return deepcopy(self._states[case_id])
