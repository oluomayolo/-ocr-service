# OCR Code Scanner Service

A REST API built with Python and FastAPI that scans documents and extracts:
- Text content using Tesseract OCR
- QR codes and barcodes using pyzbar

## Tech Stack
- Python 3.14
- FastAPI
- Tesseract OCR
- pyzbar
- OpenCV
- pdf2image

## How It Works
Send any image or PDF to the `/scan` endpoint and receive structured JSON
containing all text and codes detected in the document.

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Install Tesseract: https://github.com/UB-Mannheim/tesseract/wiki
3. Install Poppler: https://github.com/oschwartz10612/poppler-windows/releases
4. Run the server: `uvicorn main:app --reload`
5. Open: http://127.0.0.1:8000/docs

## API Endpoints
- `GET /` — Health check
- `POST /scan` — Upload a file and receive OCR results