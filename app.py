import os

import streamlit as st

from database.db import get_history, save_research
from tools.pdf_export import make_pdf
from workflow.graph import build_graph

st.set_page_config(page_title="AI Research Agent", page_icon="🔎")

# Access code: stops strangers from using up your free API limits.
# If APP_PASSWORD is not set, the app opens without a code.
password = os.getenv("APP_PASSWORD")
if password and st.text_input("Access code", type="password") != password:
    st.info("Enter the access code to use this app.")
    st.stop()

st.title("🔎 AI Research Agent")

topic = st.text_input("Research topic", max_chars=300,
                      placeholder="Applications of AI in Healthcare")

# Run the research
if st.button("Start Research", type="primary"):
    st.session_state.pop("result", None)

    if not topic.strip():
        st.warning("Please enter a research topic.")
    else:
        result = {"errors": []}
        with st.status("Researching...", expanded=True) as status:
            try:
                start = {"topic": topic.strip(), "errors": []}
                for step in build_graph().stream(start, stream_mode="updates"):
                    for node, update in step.items():
                        st.write(f"Finished: {node.replace('_', ' ')}")
                        result["errors"] += update.get("errors", [])
                        result.update(
                            {k: v for k, v in update.items() if k != "errors"}
                        )
            except Exception as error:
                result["errors"].append(f"Workflow stopped: {error}")
            state = "complete" if result.get("report") else "error"
            status.update(
                label="Finished" if state == "complete" else "Stopped",
                state=state,
            )
        st.session_state["result"] = result

        # Save successful reports
        if result.get("report"):
            try:
                save_research(topic.strip(), result["report"], result["sources"])
            except Exception as error:
                st.warning(f"Could not save history: {error}")

# Sidebar: earlier reports
st.sidebar.header("Research history")
try:
    for row_id, past_topic, created_at, report in get_history():
        label = f"{past_topic} ({created_at})"
        if st.sidebar.button(label, key=f"past_{row_id}"):
            st.session_state["result"] = {"report": report, "errors": []}
except Exception as error:
    st.sidebar.warning(f"Could not load history: {error}")

# Show the current report
if "result" in st.session_state:
    result = st.session_state["result"]
    for message in result["errors"]:
        st.warning(message)

    if result.get("report"):
        st.download_button(
            "Download PDF",
            data=make_pdf(result["report"]),
            file_name="research_report.pdf",
            mime="application/pdf",
        )
        st.markdown(result["report"].replace("$", "\\$"))
    else:
        st.error("No report was created. See the messages above.")