# Agentic KYC

An auditable AI operations platform skeleton for banking KYC, account recovery, AML investigation, human review, and customer communication.

This project models the architecture as a deterministic supervisor workflow:

```text
User request -> Intent router -> Planner -> Identity agent -> Banking agent
             -> AML agent -> Reflection agent -> HITL or Decision
             -> Communication agent -> Audit/state store
```

The demo uses mock enterprise tools and a small graph runner so it works locally without external services. The module boundaries are intentionally compatible with LangGraph, FastAPI, PostgreSQL checkpointing, OCR, face verification, and real banking integrations.

## Quick start

```bash
cd agentic-kyc
python3 -m venv .venv
source .venv/bin/activate
python -m app.main "My account is frozen. I am Rahul Kumar, Aadhaar 1234-5678-9012, account 00012345"
```

Run tests:

```bash
python -m unittest discover -s tests
```

Optional API:

```bash
pip install fastapi uvicorn
uvicorn app.api.server:app --reload
```

Optional Streamlit dashboard:

```bash
pip install streamlit
streamlit run app/ui/streamlit_app.py
```

## Project layout

```text
app/
  agents/        Specialized agents with one responsibility each
  api/           FastAPI adapter
  database/      In-memory checkpoint/audit store, replaceable with PostgreSQL
  graphs/        Workflow graph and HITL resume behavior
  models/        Dataclasses and enums for state/contracts
  services/      Orchestration service
  tools/         Mock enterprise system tools
  ui/            Streamlit V3-style dashboard
tests/           Workflow and tool tests
```

## Production next steps

- Replace `app.database.memory_store.MemoryStore` with PostgreSQL-backed checkpointing.
- Swap mock tools with CBS, Aadhaar/PAN, AML, OCR, and face verification providers.
- Use LangGraph nodes/checkpointers in `app.graphs.kyc_graph` while preserving the same state contracts.
- Add OpenTelemetry/LangSmith traces around every agent and tool call.
- Add Keycloak/Auth0 authentication and role-based HITL approvals.
