import pytesseract
from PIL import Image

def extract_text(image_path: str):
    try:
        image = Image.open(image_path)
        text = pytesseract.image_to_string(image)
        return text.strip()
    except Exception as e:
        raise Exception(f"OCR Error: {str(e)}")