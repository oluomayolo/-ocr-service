import pytesseract
from pyzbar.pyzbar import decode
from PIL import Image
import cv2
import numpy as np
from pdf2image import convert_from_path
import os

# WINDOWS USERS ONLY: uncomment and set your path if tesseract --version works
# but Python still can't find it
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def preprocess_image(image: Image.Image) -> Image.Image:
    """Convert image to high-contrast black & white for better OCR accuracy."""
    img_array = np.array(image.convert("RGB"))
    gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
    _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return Image.fromarray(thresh)


def extract_text(image: Image.Image) -> str:
    """Use Tesseract to read all text from a single image."""
    processed = preprocess_image(image)
    return pytesseract.image_to_string(processed).strip()


def extract_codes(image: Image.Image) -> list[dict]:
    """Use pyzbar to find and decode any QR codes or barcodes in the image."""
    img_array = np.array(image.convert("RGB"))
    decoded_objects = decode(img_array)
    results = []
    for obj in decoded_objects:
        results.append({
            "type": obj.type,
            "data": obj.data.decode("utf-8"),
            "rect": {
                "left": obj.rect.left,
                "top": obj.rect.top,
                "width": obj.rect.width,
                "height": obj.rect.height,
            }
        })
    return results


def process_file(file_path: str) -> dict:
    """Main processor — handles PDFs and images, runs OCR and code detection on each page."""
    ext = os.path.splitext(file_path)[1].lower()
    images = []

    if ext == ".pdf":
        images = convert_from_path(file_path)
    elif ext in [".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".webp"]:
        images = [Image.open(file_path)]
    else:
        raise ValueError(f"Unsupported file type: {ext}")

    all_text = []
    all_codes = []

    for i, img in enumerate(images):
        page_num = i + 1
        text = extract_text(img)
        codes = extract_codes(img)

        if text:
            all_text.append({"page": page_num, "text": text})
        if codes:
            for code in codes:
                code["page"] = page_num
            all_codes.extend(codes)

    return {
        "pages_processed": len(images),
        "text_blocks": all_text,
        "codes_found": all_codes,
    }