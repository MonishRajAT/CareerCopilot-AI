import fitz
import pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Users\Thyagaraju\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"
)


def extract_text_with_ocr(pdf_path):
    text = ""
    pdf = fitz.open(pdf_path)
    for page_num in range(len(pdf)):
        page = pdf.load_page(page_num)
        pix = page.get_pixmap(
            matrix=fitz.Matrix(2, 2)
        )
        img = Image.frombytes(
            "RGB",
            [pix.width, pix.height],
            pix.samples
        )
        page_text = (
            pytesseract.image_to_string(img)
        )
        text += page_text + "\n"
    return text