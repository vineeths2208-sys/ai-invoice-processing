# AI Invoice Processing System

An AI-assisted invoice processing application built using Python, Machine Learning, OCR, FastAPI, and Streamlit.

## Project Overview

The AI Invoice Processing System helps automate invoice data extraction and validation. Users can upload PDF invoices or CSV invoice datasets, analyze invoice information, identify potential issues, and download reports.

## Key Features

- **PDF Processing:** Extract invoice text using PyMuPDF.
- **OCR:** Extract text from scanned invoices using Tesseract OCR.
- **Data Processing:** Clean and analyze invoice data using Pandas.
- **Duplicate Detection:** Identify repeated invoice numbers.
- **Invoice Validation:** Check missing invoice numbers and incorrect invoice totals.
- **Machine Learning:** Use Logistic Regression and Random Forest models to flag invoices for review.
- **REST API:** Process invoice data through FastAPI.
- **Interactive Dashboard:** Upload invoices and view analysis results using Streamlit.
- **Report Export:** Download processed invoice reports as CSV files.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas, NumPy | Data processing |
| Scikit-learn | Machine Learning |
| PyMuPDF | PDF text extraction |
| Tesseract OCR | Scanned invoice text extraction |
| FastAPI | Backend API |
| Streamlit | Dashboard |
| Joblib | Model persistence |
| Git and GitHub | Version control |

## Project Structure

```text
AI_Invoice_Processing_System/
├── app/
│   ├── api.py
│   └── dashboard.py
├── data/
│   ├── raw/
│   └── processed/
├── documents/
├── models/
├── notebooks/
├── outputs/
├── src/
├── tests/
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI_Invoice_Processing_System
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Tesseract OCR

Install the Tesseract OCR engine separately and configure its executable path in the Python application.

## Run the Application

### Terminal 1 – Start FastAPI

```bash
uvicorn app.api:app --reload
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### Terminal 2 – Start Streamlit

```bash
streamlit run app/dashboard.py
```

Dashboard:

```text
http://localhost:8501
```

## Validation Checks

The application includes checks for:

- Missing invoice numbers
- Duplicate invoice numbers
- Differences between expected and reported totals
- Machine-learning review predictions

## Testing

Run the automated tests:

```bash
python -m unittest discover -s tests -v
```

## Important Limitations

- The current machine-learning training dataset is synthetic and small.
- Model performance on real-world invoices has not yet been established.
- PDF extraction and OCR may require adjustments for different invoice layouts.
- Invoice flags are intended to support human review, not automatically establish fraud or wrongdoing.

## Future Improvements

- Support additional invoice formats and layouts.
- Improve OCR and field extraction accuracy.
- Train and evaluate models using real, labelled invoice datasets.
- Add user authentication and database integration.
- Add invoice history and advanced analytics.

## Author

Developed as a Machine Learning and Python portfolio project.
