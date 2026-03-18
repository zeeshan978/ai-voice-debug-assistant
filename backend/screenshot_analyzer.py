import pytesseract
from PIL import Image
import ollama

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def analyze_screenshot(path):
    img = Image.open(path)

    text = pytesseract.image_to_string(img, config="--psm 6")

    if not text.strip():
        return "No code detected"

    response = ollama.chat(
        model="gemma:2b",
        messages=[
            {
                "role": "user",
                "content": f"Find error in this code:\n{text}"
            }
        ]
    )

    return response["message"]["content"]