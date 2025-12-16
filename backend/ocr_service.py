import pytesseract
from PIL import Image
from pathlib import Path

# Windows Tesseract path
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def extract_text_from_image(image_path: str) -> str:
    if not Path(image_path).exists():
        raise FileNotFoundError(f"Image not found: {image_path}")
    
    try:
        image = Image.open(image_path)
        if image.mode != 'L':
            image = image.convert('L')
        
        text = pytesseract.image_to_string(image, lang='eng', config='--psm 6')
        
        lines = text.split('\n')
        cleaned = [' '.join(line.split()) for line in lines if line.strip()]
        return '\n'.join(cleaned)
    except Exception as e:
        print(f"OCR error: {e}")
        return ""

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        result = extract_text_from_image(sys.argv[1])
        print(result)
