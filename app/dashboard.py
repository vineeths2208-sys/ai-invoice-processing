
import sys
import subprocess
from pathlib import Path

import streamlit as st
import pandas as pd
import requests

# ==========================================
# PROJECT CONFIGURATION
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

st.set_page_config(
    page_title="AI Invoice Intelligence",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed"
)

API_URL = "http://127.0.0.1:8000/analyze"

# ==========================================
# CHATBOT SESSION STATE
# ==========================================

if "chat_open" not in st.session_state:
    st.session_state.chat_open = False

if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = [
        {
            "role": "assistant",
            "content": (
                "Hello! I'm your AI Invoice Assistant. "
                "Ask me anything about your uploaded invoices."
            )
        }
    ]


# ==========================================
# PREMIUM AI DARK DESIGN
# ==========================================

st.markdown("""

<style>
:root {
    --bg: #212121;
    --panel: #2f2f2f;
    --panel-soft: #383838;
    --border: rgba(255,255,255,.10);
    --text: #ECECEC;
    --muted: #AFAFAF;
    --accent: #10A37F;
    --accent-hover: #1A8F70;
}

/* Main application */
.stApp {
    background: var(--bg);
    color: var(--text);
    font-family: Inter, "Segoe UI", sans-serif;
}
.block-container {
    max-width: 1320px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}
h1, h2, h3, h4, p, label, li {
    color: var(--text);
}
[data-testid="stMarkdownContainer"] p { color: #D1D1D1; }
.stCaption, [data-testid="stCaptionContainer"] { color: var(--muted) !important; }
hr { border-color: rgba(255,255,255,.12); }

/* Header */
.hero {
    background: linear-gradient(135deg, #303030, #252525);
    padding: 34px 38px;
    border: 1px solid var(--border);
    border-radius: 22px;
    margin-bottom: 28px;
    box-shadow: 0 12px 32px rgba(0,0,0,.18);
}
.hero h1 {
    color: #FFFFFF !important;
    font-size: clamp(30px, 4vw, 40px);
    font-weight: 750;
    letter-spacing: -.8px;
}
.hero p { color: #C8C8C8 !important; font-size: 15px; }
.section-heading {
    color: #FFFFFF;
    font-size: 23px;
    font-weight: 700;
    margin: 28px 0 15px;
    letter-spacing: -.3px;
}

/* Content cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #2B2B2B;
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 18px;
    box-shadow: 0 8px 24px rgba(0,0,0,.12);
    transition: border-color .2s ease, background .2s ease;
}
div[data-testid="stVerticalBlockBorderWrapper"]:hover {
    border-color: rgba(16,163,127,.48);
    background: #303030;
}

/* Inputs */
.stTextInput input, .stTextArea textarea, .stNumberInput input,
[data-baseweb="select"] > div {
    background: #212121 !important;
    color: #ECECEC !important;
    border: 1px solid #555555 !important;
    border-radius: 12px !important;
}
[data-testid="stFileUploader"] {
    background: #242424;
    border: 1px dashed #777777;
    border-radius: 15px;
    padding: 15px;
}
[data-testid="stFileUploader"] * { color: #E5E5E5 !important; }
[data-testid="stFileUploader"] button {
    background: #3A3A3A !important;
    color: #FFFFFF !important;
    border: 1px solid #666666 !important;
    border-radius: 10px !important;
}

/* Buttons */
.stButton > button, .stDownloadButton > button,
.stFormSubmitButton > button {
    background: var(--accent) !important;
    color: #FFFFFF !important;
    border: 1px solid transparent !important;
    border-radius: 12px !important;
    padding: 10px 20px !important;
    min-height: 44px;
    font-weight: 650 !important;
    transition: background .2s ease, transform .2s ease;
}
.stButton > button:hover, .stDownloadButton > button:hover,
.stFormSubmitButton > button:hover {
    background: var(--accent-hover) !important;
    transform: translateY(-1px);
}

/* Metrics */
[data-testid="stMetric"] {
    background: #2B2B2B;
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 18px;
}
[data-testid="stMetricLabel"] { color: #BDBDBD !important; font-weight: 650 !important; }
[data-testid="stMetricValue"] { color: #FFFFFF !important; font-weight: 750 !important; }

/* Data tables and alerts */
[data-testid="stDataFrame"], [data-testid="stTable"] {
    border: 1px solid var(--border);
    border-radius: 13px;
    overflow: hidden;
}
[data-testid="stAlert"] { border-radius: 13px; }
.footer { text-align:center; color:#AFAFAF; padding:25px; font-size:13px; }

/* Floating chatbot launcher */
.st-key-chat_launcher {
    position: fixed;
    right: 24px;
    bottom: 24px;
    z-index: 999998;
}
.st-key-chat_launcher button {
    background: var(--accent) !important;
    border: 1px solid rgba(255,255,255,.18) !important;
    border-radius: 28px !important;
    color: #FFFFFF !important;
    box-shadow: 0 8px 24px rgba(0,0,0,.38);
}

/* Right-side chatbot drawer - slide in */
.st-key-chat_drawer {
    position: fixed;
    top: 0;
    right: 0;
    width: min(430px, 96vw);
    height: 100vh;
    overflow-y: auto;
    z-index: 999999;
    background: #212121;
    border-left: 1px solid rgba(255,255,255,.12);
    box-shadow: -16px 0 42px rgba(0,0,0,.48);
    padding: 22px;
    animation: invoiceChatSlideIn .30s ease-out;
}
.st-key-chat_drawer [data-testid="stChatMessage"] {
    background: #2F2F2F;
    border: 1px solid rgba(255,255,255,.08);
    border-radius: 14px;
    padding: 11px;
}
.st-key-chat_drawer [data-testid="stChatMessage"] p { color: #ECECEC !important; }
.st-key-chat_drawer [data-testid="stVerticalBlockBorderWrapper"] {
    background: #2B2B2B;
}
@keyframes invoiceChatSlideIn {
    from { transform: translateX(100%); }
    to { transform: translateX(0); }
}
@media (max-width: 700px) {
    .block-container { padding-left: 1rem; padding-right: 1rem; }
    .hero { padding: 25px; }
    .st-key-chat_drawer { width: 100vw; }
}
</style>

""", unsafe_allow_html=True)


# ==========================================
# HERO HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <h1>📄 AI Invoice Intelligence</h1>
    <p>
        Intelligent invoice extraction, automated validation
        and machine learning-powered invoice analysis.
    </p>
    <p>
        ✦ Smart PDF Processing &nbsp;&nbsp;
        ✦ Data Validation &nbsp;&nbsp;
        ✦ AI Analysis
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# PDF INVOICE PROCESSING
# ==========================================

st.markdown(
    '<div class="section-heading">📑 PDF Invoice Processing</div>',
    unsafe_allow_html=True
)

with st.container(border=True):

    st.subheader("Upload PDF Invoice")
    st.write("Extract invoice information and validate the invoice automatically.")

    pdf_file = st.file_uploader(
        "Select your PDF invoice",
        type=["pdf"],
        key="pdf_upload"
    )

    if pdf_file is not None:

        documents_dir = PROJECT_ROOT / "documents"
        outputs_dir = PROJECT_ROOT / "outputs"

        documents_dir.mkdir(exist_ok=True)
        outputs_dir.mkdir(exist_ok=True)

        pdf_path = documents_dir / "uploaded_invoice.pdf"

        with open(pdf_path, "wb") as file:
            file.write(pdf_file.getvalue())

        st.success(f"Successfully uploaded: {pdf_file.name}")

        if st.button("🔍 Analyze PDF Invoice", key="analyze_pdf"):

            try:
                with st.spinner("Extracting and validating invoice..."):

                    result = subprocess.run(
                        [
                            sys.executable,
                            str(
                                PROJECT_ROOT /
                                "src" /
                                "pdf_invoice_analyzer.py"
                            )
                        ],
                        cwd=str(PROJECT_ROOT),
                        capture_output=True,
                        text=True,
                        check=True
                    )

                report_path = (
                    outputs_dir /
                    "pdf_invoice_validation_report.csv"
                )

                if report_path.exists():

                    results = pd.read_csv(report_path)

                    st.subheader("📋 PDF Analysis Report")

                    st.dataframe(
                        results,
                        width="stretch",
                        hide_index=True
                    )

                    st.success("PDF analysis completed successfully!")

                    st.download_button(
                        "⬇ Download PDF Report",
                        data=results.to_csv(index=False),
                        file_name="pdf_invoice_report.csv",
                        mime="text/csv"
                    )

                else:
                    st.error("PDF report was not generated.")

            except subprocess.CalledProcessError as error:
                st.error("PDF analysis failed.")
                st.code(error.stderr or error.stdout)

            except Exception as error:
                st.error(f"Unexpected error: {error}")


# ==========================================
# CSV INVOICE PROCESSING
# ==========================================

st.markdown(
    '<div class="section-heading">📊 CSV Invoice Processing</div>',
    unsafe_allow_html=True
)

with st.container(border=True):

    st.subheader("Upload CSV Invoice Data")
    st.write("Analyze multiple invoices using the AI invoice processing API.")

    uploaded_file = st.file_uploader(
        "Select your CSV file",
        type=["csv"],
        key="csv_upload"
    )

    if uploaded_file is not None:

        try:
            df = pd.read_csv(uploaded_file)

            st.subheader("📁 Uploaded Invoice Data")

            st.dataframe(
                df,
                width="stretch",
                hide_index=True
            )

            if st.button("🚀 Analyze CSV Invoices", key="analyze_csv"):

                required_columns = [
                    "vendor",
                    "invoice_number",
                    "date",
                    "quantity",
                    "unit_price",
                    "tax",
                    "total"
                ]

                if not all(col in df.columns for col in required_columns):

                    st.error(
                        "CSV is missing required invoice columns."
                    )

                else:

                    try:
                        with st.spinner("AI is analyzing your invoices..."):

                            response = requests.post(
                                API_URL,
                                json=df.fillna("").to_dict(
                                    orient="records"
                                ),
                                timeout=60
                            )

                        if response.status_code == 200:

                            results = pd.DataFrame(
                                response.json()["results"]
                            )

                            st.subheader("📈 Invoice Analysis Results")

                            total_invoices = len(results)

                            review_count = (
                                results["final_status"]
                                .fillna("")
                                .str.startswith("Needs Review")
                                .sum()
                            )

                            valid_count = (
                                total_invoices - review_count
                            )

                            # Dashboard metrics
                            col1, col2, col3 = st.columns(3)

                            col1.metric(
                                "📄 Total Invoices",
                                total_invoices
                            )

                            col2.metric(
                                "✅ Valid Invoices",
                                valid_count
                            )

                            col3.metric(
                                "⚠️ Needs Review",
                                review_count
                            )

                            st.subheader("📋 Detailed Invoice Report")

                            st.dataframe(
                                results,
                                width="stretch",
                                hide_index=True
                            )

                            st.download_button(
                                "⬇ Download Invoice Report",
                                data=results.to_csv(index=False),
                                file_name="invoice_report.csv",
                                mime="text/csv"
                            )

                        else:
                            st.error(
                                f"API Error: {response.status_code}"
                            )
                            st.code(response.text)

                    except requests.exceptions.ConnectionError:
                        st.error(
                            "Backend is not running. "
                            "Start FastAPI in Terminal 1."
                        )

                    except requests.exceptions.Timeout:
                        st.error(
                            "API request timed out. Please try again."
                        )

        except Exception as error:
            st.error(f"Could not read CSV file: {error}")


# ==========================================
# AI INVOICE CHATBOT
# ==========================================

# Floating chatbot launcher
with st.container(key="chat_launcher"):
    if st.button(
        "💬 Chat with AI",
        key="open_invoice_chat",
        use_container_width=True
    ):
        st.session_state.chat_open = not st.session_state.chat_open
        st.rerun()


# Right-side chatbot drawer
if st.session_state.chat_open:

    with st.container(key="chat_drawer"):

        title_col, close_col = st.columns([5, 1])

        with title_col:
            st.subheader("🤖 AI Invoice Assistant")

        with close_col:
            if st.button("✖", key="close_invoice_chat"):
                st.session_state.chat_open = False
                st.rerun()

        st.caption("Ask questions about your uploaded invoices.")
        st.divider()

        # Display the conversation
        with st.container(height=480):
            for message in st.session_state.chat_messages:
                with st.chat_message(message["role"]):
                    st.write(message["content"])

        # Ask a question
        with st.form("invoice_chat_form", clear_on_submit=True):
            question = st.text_input(
                "Your question",
                placeholder="Example: What is the highest invoice total?"
            )
            send = st.form_submit_button(
                "Send ➤",
                use_container_width=True
            )

        if send and question.strip():
            question = question.strip()

            st.session_state.chat_messages.append({
                "role": "user",
                "content": question
            })

            try:
                with st.spinner("Searching your invoices..."):
                    from src.rag_pipeline import ask_invoice_question

                    answer = ask_invoice_question(question)

                st.session_state.chat_messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:
                st.session_state.chat_messages.append({
                    "role": "assistant",
                    "content": f"Sorry, the chatbot encountered an error: {error}"
                })

            st.rerun()

        if st.button("🗑️ Clear Chat", key="clear_invoice_chat"):
            st.session_state.chat_messages = []

            # Also clear the RAG pipeline's in-memory conversation history.
            try:
                from src import rag_pipeline
                rag_pipeline.conversation_history.clear()
            except Exception:
                pass

            st.rerun()


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<hr>
<div class="footer">
    AI Invoice Intelligence | Built with Python, Streamlit,
    FastAPI, OCR and Machine Learning
    <br><br>
    © 2026 AI Invoice Processing System
</div>
""", unsafe_allow_html=True)
