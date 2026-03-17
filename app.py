from __future__ import annotations

import json
import os
import tempfile
from datetime import datetime

import altair as alt
import pandas as pd
import streamlit as st

from smarttriage.solver import build_submission, load_patients, solve


st.set_page_config(
    page_title="SmartTriage",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded",
)


def _card_style() -> None:
    st.markdown(
        """
<style>
  .stApp { background: radial-gradient(1200px 600px at 0% 0%, #EEF2FF 0%, #FFFFFF 40%); }
  div[data-testid="stMetric"] {
    background: white;
    border: 1px solid rgba(15, 23, 42, 0.08);
    border-radius: 16px;
    padding: 14px 16px;
    box-shadow: 0 1px 2px rgba(15, 23, 42, 0.06);
  }
  .stDataFrame, .stTable {
    border: 1px solid rgba(15, 23, 42, 0.08);
    border-radius: 14px;
    overflow: hidden;
  }
</style>
        """,
        unsafe_allow_html=True,
    )


_card_style()


with st.sidebar:
    st.title("SmartTriage")
    st.caption("Triage scheduling and submission generator")

    csv_file = st.file_uploader("Upload patient CSV", type=["csv"])
    st.divider()
    st.write("**Tips**")
    st.write("- CSV must include patient_id, severity, arrival_time, treatment_time, required_specialization")
    st.write("- Specializations: TRAUMA / CARDIO / GENERAL")


st.header("Triage scheduler")
st.write(
    "Upload a CSV to generate a schedule, review the timeline, and download `submission.json`."
)


if not csv_file:
    st.info("Upload a CSV from the sidebar to get started.")
    st.stop()


with tempfile.NamedTemporaryFile(delete=False, suffix=".csv") as tmp:
    tmp.write(csv_file.getvalue())
    tmp_path = tmp.name

try:
    patients = load_patients(tmp_path)
    schedule = solve(patients)
    submission = build_submission(schedule, patients)
finally:
    try:
        os.remove(tmp_path)
    except OSError:
        pass


df_sched = pd.DataFrame(submission["treatments"])
df_pat = pd.DataFrame(
    [
        {
            "patient_id": p.pid,
            "severity": p.severity,
            "arrival_time": p.arrival,
            "treatment_time": p.treatment,
            "required_specialization": p.spec,
        }
        for p in patients
    ]
)


left, right = st.columns([1.1, 0.9], gap="large")

with left:
    st.subheader("Overview")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Patients", len(df_pat))
    m2.metric("Treatments", len(df_sched))
    m3.metric("Estimated total risk", int(submission["estimated_total_risk"]))
    makespan = int(df_sched["end_time"].max()) if not df_sched.empty else 0
    m4.metric("Makespan", makespan)

    st.subheader("Schedule timeline")
    base = (
        alt.Chart(df_sched)
        .encode(
            y=alt.Y("doctor_id:N", title="Doctor", sort=["Doctor_T", "Doctor_C", "Doctor_G"]),
            x=alt.X("start_time:Q", title="Time"),
            x2="end_time:Q",
            color=alt.Color("doctor_id:N", legend=None),
            tooltip=["patient_id", "doctor_id", "start_time", "end_time"],
        )
        .properties(height=240)
    )
    bars = base.mark_bar(size=22, cornerRadius=6)
    labels = (
        alt.Chart(df_sched)
        .mark_text(align="left", baseline="middle", dx=6, color="#0F172A")
        .encode(
            y=alt.Y("doctor_id:N", sort=["Doctor_T", "Doctor_C", "Doctor_G"]),
            x=alt.X("start_time:Q"),
            text="patient_id:N",
        )
    )
    st.altair_chart((bars + labels).interactive(), use_container_width=True)

    st.subheader("Treatments")
    st.dataframe(df_sched, use_container_width=True, hide_index=True)

with right:
    st.subheader("Patients")
    st.dataframe(df_pat, use_container_width=True, hide_index=True)

    st.subheader("Download submission")
    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    out_name = f"submission-{ts}.json"
    st.download_button(
        "Download submission.json",
        data=json.dumps(submission, indent=2).encode("utf-8"),
        file_name=out_name,
        mime="application/json",
        use_container_width=True,
        type="primary",
    )

