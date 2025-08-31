# DocuExtractor

[![Python](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.116.1+-green.svg)](https://fastapi.tiangolo.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A robust FastAPI-based service for uploading and extracting text from PDF documents. Built with asynchronous support for efficient file handling and text parsing.

## 🚀 Features

- **PDF Upload & Processing**: Securely upload PDF files via REST API
- **Text Extraction**: Extract text content from uploaded PDF documents
- **Asynchronous Operations**: High-performance async file handling using aiofiles
- **Error Handling**: Comprehensive error management with custom exceptions
- **FastAPI Integration**: Built on FastAPI for modern, scalable API development
- **File Validation**: Automatic content-type validation for PDF files only

## 📋 Requirements

- Python 3.10 or higher
- Dependencies: aiofiles, fastapi[standard], pymupdf

## 🛠️ Installation

1. **Clone the repository:**
   ```bash
   git clone git https://github.com/Rohanpudasaini/DocuExtractor.git
   cd SocDumo
   ```

2. **Install dependencies using uv (recommended):**
   ```bash
   uv sync
   ```

3. **Run the application:**
   ```bash
   uv run fastapi dev main.py
   ```

   Or with Python:
   ```bash
   python -m uvicorn main:app --reload
   ```

## 📖 Usage

Once the server is running, you can access the API at `http://localhost:8000`.

### API Endpoints

#### GET /
Returns a welcome message.

**Response:**
```json
{
  "message": "Welcome To DocuExtractor"
}
```

#### POST /upload
Upload a PDF file to extract its text content.

**Parameters:**
- `file`: PDF file (multipart/form-data)

**Response:**
```json
{
  "filename": "example.pdf",
  "content_type": "application/pdf",
  "message": "file saved",
  "file_content": "Extracted text from the PDF..."
}
```

**Example using curl:**
```bash
curl -X POST "http://localhost:8000/upload" \
     -H "accept: application/json" \
     -H "Content-Type: multipart/form-data" \
     -F "file=@example.pdf"
```

## 🏗️ Project Structure

```
SocDumo/
├── main.py                 # FastAPI application entry point
├── files/
│   ├── __init__.py         # Service factory and initialization
│   ├── file_service.py     # Base file service interface
│   └── pdf_service.py      # PDF-specific service implementation
├── lib/
│   ├── __init__.py
│   └── errors.py           # Custom error classes
├── uploads/                # Directory for uploaded files
├── pyproject.toml          # Project configuration and dependencies
└── README.md               # This file
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request


---

*Built with ❤️ using FastAPI and Python*
