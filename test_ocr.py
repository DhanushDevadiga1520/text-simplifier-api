import pytesseract
from PIL import Image

# Tell python where tesseract is (Windows fix)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

image = Image.open("sample.png")   # we will add image
text = pytesseract.image_to_string(image)

print("Detected Text:")
print(text)