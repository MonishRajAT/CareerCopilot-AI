from pypdf import PdfReader
from src.core.ocr_loader import extract_text_with_ocr


def load_pdf(pdf_path: str) -> str:
    """
    Extract text from a PDF.

    Strategy:
    1. Try normal PDF extraction.
    2. If little/no text is found,
       fall back to OCR.
    """
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    # Normal PDF worked
    if len(text.strip()) > 100:
        print(
            "Using normal PDF extraction..."
        )
        return text

    # Fallback to OCR
    print(
        "Using OCR extraction..."
    )
    return extract_text_with_ocr(
        pdf_path
    )