from __future__ import annotations

try:
    from fastapi import FastAPI
    from pydantic import BaseModel
except ImportError as exc:  # pragma: no cover
    raise RuntimeError("Install API dependencies with: pip install '.[api]'") from exc

from app.services.workflow_service import WorkflowService

app = FastAPI(title="Agentic KYC")
service = WorkflowService()


class StartRequest(BaseModel):
    message: str


class ResumeRequest(BaseModel):
    approved: bool
    reviewer: str
    notes: str = ""


@app.post("/cases")
def create_case(request: StartRequest) -> dict[str, object]:
    return service.start(request.message)


@app.post("/cases/{case_id}/resume")
def resume_case(case_id: str, request: ResumeRequest) -> dict[str, object]:
    return service.resume(case_id, request.approved, request.reviewer, request.notes)
