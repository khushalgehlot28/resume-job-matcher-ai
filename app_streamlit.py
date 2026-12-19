"""OPTIONAL Streamlit UI - not required for the core project or tests.
Install separately (pip install streamlit), then: streamlit run app_streamlit.py
Untested in the zero-dependency environment; the tested paths are the CLI and demo/index.html."""
try:
    import streamlit as st
except ImportError as exc:
    raise SystemExit("Streamlit is optional and not installed. Run: pip install streamlit") from exc
from src.matcher import rank_jobs
from src.cli import load_sample
st.title("Resume-Job Matcher AI")
sample=load_sample()
resume=st.text_area("Resume text",sample["resumes"][0]["text"],height=160)
if st.button("Rank sample jobs") and resume.strip():
    for r in rank_jobs(resume,sample["jobs"]):
        st.subheader(f"{r.title} - {r.score_percent}%")
        st.write("Matched:",", ".join(r.matched_skills) or "none")
        st.write("Skill gaps:",", ".join(r.missing_skills) or "none")
