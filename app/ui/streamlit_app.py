from __future__ import annotations

try:
    import streamlit as st
except ImportError as exc:  # pragma: no cover
    raise RuntimeError("Install UI dependencies with: pip install '.[ui]'") from exc

from app.services.workflow_service import WorkflowService

st.set_page_config(page_title="Agentic KYC", layout="wide")

if "service" not in st.session_state:
    st.session_state.service = WorkflowService()
if "case" not in st.session_state:
    st.session_state.case = None

st.title("Agentic KYC Operations")

message = st.text_area(
    "Customer request",
    "My account is frozen. I am Rahul Kumar, Aadhaar 1234-5678-9012, account 00012345",
)

if st.button("Start workflow", type="primary"):
    st.session_state.case = st.session_state.service.start(message)

case = st.session_state.case
if case:
    st.subheader(f"Case {case['case_id']}")
    st.metric("Status", case["status"])

    cols = st.columns(5)
    for idx, key in enumerate(["intent", "identity", "banking", "aml", "reflection"]):
        with cols[idx]:
            st.caption(key.replace("_", " ").title())
            st.json(case[key])

    if case["status"] == "waiting_for_human":
        st.warning("Human review required")
        notes = st.text_input("Reviewer notes", "Reviewed evidence and approved recovery.")
        approve_col, reject_col = st.columns(2)
        with approve_col:
            if st.button("Approve"):
                st.session_state.case = st.session_state.service.resume(
                    case["case_id"], approved=True, reviewer="ops.officer", notes=notes
                )
                st.rerun()
        with reject_col:
            if st.button("Reject"):
                st.session_state.case = st.session_state.service.resume(
                    case["case_id"], approved=False, reviewer="ops.officer", notes=notes
                )
                st.rerun()

    st.subheader("Communication")
    st.json(case["communication"])

    st.subheader("Audit trail")
    st.dataframe(case["audit_trail"], use_container_width=True)
