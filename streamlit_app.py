import streamlit as st
import requests


API_URL = "http://127.0.0.1:8000"


st.set_page_config(
    page_title="ComplianceOS",
    page_icon="⚖️",
    layout="wide"
)


st.title("⚖️ ComplianceOS")

st.markdown(
    """
Multi-Agent Legal Compliance RAG System

Features:
- PDF Upload & Indexing
- Retrieval-Augmented Generation
- Multi-Agent Compliance Analysis
- Risk Assessment
- LangGraph Workflow Orchestration
"""
)


# -----------------------------
# SIDEBAR
# -----------------------------

st.sidebar.header("System")

if st.sidebar.button("Check Backend Status"):

    try:

        response = requests.get(
            f"{API_URL}/"
        )

        st.sidebar.success(
            response.json()["message"]
        )

    except Exception as e:

        st.sidebar.error(
            f"Backend unavailable: {e}"
        )


# -----------------------------
# DOCUMENT UPLOAD
# -----------------------------

st.header("📄 Upload Compliance Document")

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    if st.button("Upload & Index"):

        with st.spinner(
            "Uploading and indexing document..."
        ):

            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file,
                    "application/pdf"
                )
            }

            response = requests.post(
                f"{API_URL}/upload",
                files=files
            )

            if response.status_code == 200:

                st.success(
                    response.json()["message"]
                )

            else:

                st.error(
                    "Upload failed."
                )


# -----------------------------
# QUERY SECTION
# -----------------------------

st.header("🔍 Compliance Query")

query = st.text_area(
    "Ask a compliance/legal question",
    height=150
)

if st.button("Run Analysis"):

    if not query.strip():

        st.warning(
            "Please enter a query."
        )

    else:

        with st.spinner(
            "Running multi-agent analysis..."
        ):

            response = requests.post(
                f"{API_URL}/query",
                json={
                    "query": query
                }
            )

            if response.status_code == 200:

                result = response.json()

                st.success(
                    "Analysis complete."
                )

                # -----------------------------
                # COMPLIANCE ANALYSIS
                # -----------------------------

                st.subheader(
                    "📘 Compliance Analysis"
                )

                st.write(
                    result[
                        "compliance_analysis"
                    ]
                )

                # -----------------------------
                # RISK ASSESSMENT
                # -----------------------------

                st.subheader(
                    "⚠️ Risk Assessment"
                )

                st.write(
                    result[
                        "risk_assessment"
                    ]
                )

                # -----------------------------
                # RETRIEVED CHUNKS
                # -----------------------------

                with st.expander(
                    "📚 Retrieved Context Chunks"
                ):

                    for idx, chunk in enumerate(
                        result[
                            "retrieved_chunks"
                        ],
                        start=1
                    ):

                        st.markdown(
                            f"### Chunk {idx}"
                        )

                        st.write(chunk)

                        st.divider()

            else:

                st.error(
                    "Query failed."
                )