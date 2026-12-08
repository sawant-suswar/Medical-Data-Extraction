
# Medical Data Extraction

Medical Data Extraction is a web-based application developed for extraction of medical data from documents such as prescription and patient_details form using computer vision and pytesseract

The application is developed in python, FastAPI as backend API developement, Streamlit for  user interface, computer vision and pytesseract for data extraction.

## Features

- Upload and Extract Data Medical Document.
- Pre-Processing on the Document.
- Parser Extraction Categorized according to the Document Type.
- Interactive UI using Streamlit.


## Tech Stack

**Programming Language:** Python

**Frontend:** Streamlit

**Backend:** FastAPI, Uvicorn

**Libraries:** pandas, request, pytest, open-cv, pytesseract



## Architecture

<img width="1235" height="525" alt="Document_processing_workflow" src="https://github.com/user-attachments/assets/abe3c061-51ce-4b0b-a62f-86741ea4518d" />



## Project Structure

```text
Medical-Data-Extraction/
│
├── backend/
│   ├── notebook
│   ├── resources
│   ├── uploads
│   ├── src
│        └── extractor.py
│        └── generic_parser.py
│        └── main.py
│        └── patient_details_parser.py
│        └── prescription_parser.py
│        └── util.py
│   └── test
│        └── test_patient_details_parser.py
│        └── test_prescription_parser.py
│
├── frontend/
│   ├── main.py
│
|
├── .env
├── requirements.txt
└── README.md
```

- backend/: Contains Extractor and Paerser code, FastAPI server endpoints and unit tests for parser code.
- frontend/: Contains Streamlit application code.
- requirements.txt: List the required python packages.
- README.md: Provides an overview and instructions for the project.


## Pre-requisites

Make sure the following software is installed:

- Python 3.12 or above
- Poppler 
- Tesseract-OCR

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/username/Medical-Data-Extraction.git
```

### 2. Navigate to the project directory
``` bash
cd Medical-Data-Extraction
```

### 3. Create a virtual environment
```bash
python -m venv .venv
```

### 4. Activate the virtual environment
```bash
Windows:

.venv\Scripts\activate

Linux/macOS:

source .venv/bin/activate
```

### 5. Install dependencies
```bash
pip install -r requirements.txt
```

### 6. Run FastAPI server (server.py)
```bash
uvicorn main:app --reload

Access API Documentation:

http://127.0.0.1:8000/docs
```

### 7. Run Streamlit application
```bash
streamlit run main.py
```

