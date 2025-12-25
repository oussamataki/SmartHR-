import pytesseract
from PIL import Image
import os
import pypdf

# Common Tesseract paths on Windows
tesseract_paths = [
    r'C:\Program Files\Tesseract-OCR\tesseract.exe',
    r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe',
    r'C:\Users\taki\AppData\Local\Programs\Tesseract-OCR\tesseract.exe'
]

for path in tesseract_paths:
    if os.path.exists(path):
        pytesseract.pytesseract.tesseract_cmd = path
        break

def extract_text_from_file(file_path):
    ext = os.path.splitext(file_path)[1].lower()
    text = ""
    
    # 1. Image OCR
    if ext in ['.jpg', '.jpeg', '.png']:
        try:
            img = Image.open(file_path)
            text = pytesseract.image_to_string(img)
        except Exception as e:
            print(f"OCR Error: {e}")
            return ""
            
    # 2. PDF Handling
    elif ext == '.pdf':
        # First try pypdf (Text Layer)
        try:
            reader = pypdf.PdfReader(file_path)
            for page in reader.pages:
                t = page.extract_text()
                if t: text += t + "\n"
        except Exception as e:
            print(f"PDF Text Error: {e}")
            
        # Refine: If text is empty, it might be an image scan.
        if not text.strip():
            print("Warning: PDF contains no text (scanned?). OCR from PDF requires pdf2image + poppler.")
            text += "[Erreur: Ce PDF semble être une image scannée. Veuillez utiliser un fichier JPG/PNG ou un PDF avec texte sélectionnable.]"
            
    return text
