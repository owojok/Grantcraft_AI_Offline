# src/utils/text_extraction.py
import os
import pdfplumber
from docx import Document
from .text_sanitizer import sanitize_text

def extract_text_from_pdf(pdf_path):
    """Extract text from PDF using pdfplumber (better layout preservation)"""
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return sanitize_text(text)

def extract_text_from_docx(docx_path):
    """Extract text from DOCX — including headers/footers, in reading order"""
    full_text = []

    doc = Document(docx_path)

    # Extract headers
    for section in doc.sections:
        header = section.header
        for para in header.paragraphs:
            if para.text.strip():
                full_text.append(para.text)

    # Extract main body
    for para in doc.paragraphs:
        if para.text.strip():
            full_text.append(para.text)

    # Extract footers
    for section in doc.sections:
        footer = section.footer
        for para in footer.paragraphs:
            if para.text.strip():
                full_text.append(para.text)

    # Extract tables
    for table in doc.tables:
        for row in table.rows:
            row_text = " | ".join(cell.text.strip() for cell in row.cells if cell.text.strip())
            if row_text:
                full_text.append(row_text)

    return sanitize_text("\n".join(full_text))

def extract_text(file_path):
    """Auto-detect file type and extract text"""
    if file_path.lower().endswith(".pdf"):
        return extract_text_from_pdf(file_path)
    elif file_path.lower().endswith(".docx"):
        return extract_text_from_docx(file_path)
    else:
        raise ValueError("Unsupported file type. Please upload .pdf or .docx")
