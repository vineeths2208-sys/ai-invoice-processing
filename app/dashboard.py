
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
# PREMIUM GREEN DESIGN
# ==========================================

st.markdown("""

<style>
/* TWO-COLOR THEME:
   Navy: #102A43
   Teal: #14B8A6
*/

/* Main background */
.stApp {
    background: #102A43;
    color: #ffffff;
    font-family: "Segoe UI", sans-serif;
}

.block-container {
    max-width: 1350px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

/* Headings */
h1, h2, h3, h4 {
    color: #ffffff !important;
    font-weight: 750 !important;
}

/* Hero banner */
.hero {
    background: linear-gradient(120deg, #14B8A6, #102A43);
    padding: 42px;
    border-radius: 22px;
    margin-bottom: 30px;
    border: 1px solid #14B8A6;
    box-shadow: 0 12px 30px rgba(0,0,0,0.25);
    transition: transform 0.35s ease, box-shadow 0.35s ease;
}

.hero:hover {
    transform: translateY(-6px);
    box-shadow: 0 20px 40px rgba(20,184,166,0.25);
}

.hero h1 {
    color: white !important;
    font-size: 38px;
}

.hero p {
    color: white !important;
    font-size: 16px;
}

/* Section headings */
.section-heading {
    color: #14B8A6;
    font-size: 26px;
    font-weight: 800;
    margin: 28px 0 16px 0;
}

/* Main white cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #ffffff;
    border: 1px solid #14B8A6;
    border-radius: 20px;
    padding: 20px;
    box-shadow: 0 6px 18px rgba(0,0,0,0.18);
    transition: transform 0.3s ease,
                box-shadow 0.3s ease,
                border-color 0.3s ease;
}

/* CARD HOVER ANIMATION */
div[data-testid="stVerticalBlockBorderWrapper"]:hover {
    transform: translateY(-7px);
    box-shadow: 0 18px 35px rgba(20,184,166,0.22);
    border-color: #14B8A6;
}

/* Text inside cards */
div[data-testid="stVerticalBlockBorderWrapper"] p,
div[data-testid="stVerticalBlockBorderWrapper"] label,
div[data-testid="stVerticalBlockBorderWrapper"] h1,
div[data-testid="stVerticalBlockBorderWrapper"] h2,
div[data-testid="stVerticalBlockBorderWrapper"] h3,
div[data-testid="stVerticalBlockBorderWrapper"] h4 {
    color: #102A43 !important;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    background: #ffffff !important;
    color: #102A43 !important;
    border: 2px solid #14B8A6 !important;
    border-radius: 14px !important;
    padding: 12px 25px !important;
    font-weight: 800 !important;
    min-height: 48px;
    transition: all 0.25s ease !important;
    box-shadow: 0 5px 12px rgba(0,0,0,0.15);
}

/* BUTTON HOVER ANIMATION */
.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #14B8A6 !important;
    color: #ffffff !important;
    border-color: #14B8A6 !important;
    transform: translateY(-5px) scale(1.02);
    box-shadow: 0 12px 22px rgba(20,184,166,0.35);
}

/* Button click effect */
.stButton > button:active,
.stDownloadButton > button:active {
    transform: translateY(-1px) scale(0.98);
}

/* File uploader */
[data-testid="stFileUploader"] {
    background: #f4fffd;
    border: 2px dashed #14B8A6;
    border-radius: 16px;
    padding: 18px;
    transition: all 0.3s ease;
}

[data-testid="stFileUploader"]:hover {
    transform: translateY(-4px);
    box-shadow: 0 10px 22px rgba(20,184,166,0.18);
}

/* File uploader text */
[data-testid="stFileUploader"] label,
[data-testid="stFileUploader"] span,
[data-testid="stFileUploader"] small {
    color: #102A43 !important;
}

/* Metrics */
[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid #14B8A6;
    border-radius: 18px;
    padding: 22px;
    box-shadow: 0 6px 15px rgba(0,0,0,0.15);
    transition: transform 0.3s ease,
                box-shadow 0.3s ease;
}

/* METRIC HOVER ANIMATION */
[data-testid="stMetric"]:hover {
    transform: translateY(-7px);
    box-shadow: 0 15px 28px rgba(20,184,166,0.25);
}

[data-testid="stMetricLabel"] {
    color: #102A43 !important;
    font-weight: 700 !important;
}

[data-testid="stMetricValue"] {
    color: #14B8A6 !important;
    font-weight: 850 !important;
    font-size: 32px !important;
}

/* Data tables */
[data-testid="stDataFrame"] {
    border: 1px solid #14B8A6;
    border-radius: 14px;
    overflow: hidden;
}

/* Alerts */
[data-testid="stAlert"] {
    border-radius: 14px;
}

/* Dividers */
hr {
    border-color: #14B8A6;
    opacity: 0.5;
}

/* Footer */
.footer {
    text-align: center;
    color: #14B8A6;
    padding: 25px;
    font-size: 14px;
}

/* Smooth animation */
* {
    scroll-behavior: smooth;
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
