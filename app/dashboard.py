
import sys
import os
import subprocess
from pathlib import Path

import streamlit as st
import pandas as pd
import requests

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

# Page configuration
st.set_page_config(
    page_title="AI Invoice Processing System",
    page_icon="📄",
    layout="wide"
)

# ==================================
# CUSTOM DESIGN
# ==================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background: #f7fbf8;
    color: #263b30;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #eaf5ed;
}

/* Main title banner */
.hero {
    background: linear-gradient(120deg, #d8f3dc, #f1faf3);
    padding: 30px;
    border-radius: 18px;
    border: 1px solid #c5e5ce;
    margin-bottom: 25px;
}

.hero h1 {
    color: #1b4332;
    font-size: 32px;
    margin-bottom: 8px;
}

.hero p {
    color: #52745d;
    font-size: 16px;
    margin-bottom: 0;
}

/* Section headings */
h2, h3 {
    color: #1b4332 !important;
}

/* Buttons */
.stButton > button {
    background: #95d5a7;
    color: #123b25;
    border: 1px solid #80c995;
    border-radius: 10px;
    padding: 10px 20px;
    font-weight: 600;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    background: #74c69d;
    color: #10351f;
    border-color: #52b788;
}

/* Download buttons */
.stDownloadButton > button {
    background: #e0f2e5;
    color: #1b4332;
    border: 1px solid #a8d5b5;
    border-radius: 10px;
    font-weight: 600;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background: #ffffff;
    border: 1px dashed #95c9a4;
    border-radius: 12px;
    padding: 12px;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid #d9eadf;
    border-radius: 12px;
    padding: 18px;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border: 1px solid #d9eadf;
    border-radius: 10px;
}

/* Divider */
hr {
    border-color: #d9eadf;
}

/* Success messages */
[data-testid="stAlert"] {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ==================================
# HEADER
# ==================================

st.markdown("""
<div class="hero">
    <h1>📄 AI Invoice Processing System</h1>
    <p>
        Smart invoice extraction, validation and analysis
        powered by Python, Machine Learning and OCR.
    </p>
</div>
""", unsafe_allow_html=True)

# ==================================
# PDF UPLOAD AND VALIDATION
# ==================================

st.header("📑 PDF Invoice Processing")

with st.container(border=True):

    st.write("Upload a PDF invoice to extract and validate invoice information.")

    pdf_file = st.file_uploader(
        "Choose an invoice PDF",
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

        st.success(f"Uploaded: {pdf_file.name}")

        if st.button("🔍 Analyze PDF Invoice", key="analyze_pdf"):

            try:
                result = subprocess.run(
                    [
                        sys.executable,
                        str(PROJECT_ROOT / "src" / "pdf_invoice_analyzer.py")
                    ],
                    cwd=str(PROJECT_ROOT),
                    capture_output=True,
                    text=True,
                    check=True
                )

                report_path = (
                    outputs_dir / "pdf_invoice_validation_report.csv"
                )

                if report_path.exists():

                    results = pd.read_csv(report_path)

                    st.subheader("PDF Validation Results")
                    st.dataframe(results, width="stretch")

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

# ==================================
# CSV UPLOAD AND API ANALYSIS
# ==================================

st.divider()

st.header("📊 CSV Invoice Processing")

with st.container(border=True):

    st.write("Upload invoice data in CSV format for automated analysis.")

    uploaded_file = st.file_uploader(
        "Choose an invoice CSV",
        type=["csv"],
        key="csv_upload"
    )

    if uploaded_file is not None:

        df = pd.read_csv(uploaded_file)

        st.subheader("Uploaded Invoice Data")
        st.dataframe(df, width="stretch")

        if st.button("🔍 Analyze CSV Invoices", key="analyze_csv"):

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

                st.error("CSV is missing required invoice columns.")

            else:

                try:
                    response = requests.post(
                        "http://127.0.0.1:8000/analyze",
                        json=df.fillna("").to_dict(orient="records"),
                        timeout=60
                    )

                    if response.status_code == 200:

                        results = pd.DataFrame(
                            response.json()["results"]
                        )

                        st.subheader("Invoice Analysis Results")

                        # Dashboard metrics
                        total_invoices = len(results)

                        review_count = (
                            results["final_status"]
                            .fillna("")
                            .str.startswith("Needs Review")
                            .sum()
                        )

                        valid_count = total_invoices - review_count

                        col1, col2, col3 = st.columns(3)

                        col1.metric(
                            "Total Invoices",
                            total_invoices
                        )

                        col2.metric(
                            "Valid Invoices",
                            valid_count
                        )

                        col3.metric(
                            "Needs Review",
                            review_count
                        )

                        st.dataframe(
                            results,
                            width="stretch"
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
                        "Backend is not running. Start FastAPI in Terminal 1."
                    )

                except requests.exceptions.Timeout:
                    st.error("The API request timed out. Please try again.")
