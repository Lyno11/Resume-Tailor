import io
import docx
from pypdf import PdfReader

def extract_text_from_pdf(file_stream) -> str:
    """Extract text from a PDF file stream."""
    try:
        reader = PdfReader(file_stream)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        raise Exception(f"Failed to read PDF: {e}")

def extract_text_from_docx(file_stream) -> str:
    """Extract text from a DOCX file stream."""
    try:
        doc = docx.Document(file_stream)
        text = ""
        for para in doc.paragraphs:
            text += para.text + "\n"
        return text
    except Exception as e:
        raise Exception(f"Failed to read DOCX: {e}")

def extract_text(file_stream, filename: str) -> str:
    """Determine file type by extension and extract text."""
    if filename.lower().endswith('.pdf'):
        return extract_text_from_pdf(file_stream)
    elif filename.lower().endswith('.docx'):
        return extract_text_from_docx(file_stream)
    else:
        raise ValueError("Unsupported file format. Please upload PDF or DOCX.")
