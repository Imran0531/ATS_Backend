# import pdfplumber
# import docx
# from PIL import Image
# import pytesseract
# import os

# def extract_text_from_pdf(path):
#     texts = []
#     with pdfplumber.open(path) as pdf:
#         for page in pdf.pages:
#             texts.append(page.extract_text() or "")
#     return "\n".join(texts)

# def extract_text_from_docx(path):
#     doc = docx.Document(path)
#     return "\n".join([p.text for p in doc.paragraphs])

# def extract_text_from_image(path):
#     img = Image.open(path)
#     return pytesseract.image_to_string(img)

# def extract_text_from_file(path):
#     ext = os.path.splitext(path)[1].lower()
#     if ext in (".pdf",):
#         return extract_text_from_pdf(path)
#     elif ext in (".docx", ".doc"):
#         return extract_text_from_docx(path)
#     elif ext in (".png", ".jpg", ".jpeg", ".tiff"):
#         return extract_text_from_image(path)
#     else:
#         try:
#             with open(path, "r", encoding="utf-8") as f:
#                 return f.read()
#         except Exception:
#             return ""
 
import pdfplumber
import docx
from PIL import Image
import pytesseract
import os

def extract_text_from_pdf(path):
    texts = []
    try:
        with pdfplumber.open(path) as pdf:
            for page in pdf.pages:
                texts.append(page.extract_text() or "")
    except Exception as e:
        print(f"[extract_text_from_pdf] Error reading {path}: {e}")
    return "\n".join(texts)

def extract_text_from_docx(path):
    try:
        doc = docx.Document(path)
        return "\n".join([p.text for p in doc.paragraphs])
    except Exception as e:
        print(f"[extract_text_from_docx] Error reading {path}: {e}")
        return ""

def extract_text_from_image(path):
    try:
        img = Image.open(path)
        return pytesseract.image_to_string(img)
    except Exception as e:
        print(f"[extract_text_from_image] Error reading {path}: {e}")
        return ""

def extract_text_from_file(path):
    ext = os.path.splitext(path)[1].lower()
    if ext in (".pdf",):
        return extract_text_from_pdf(path)
    elif ext in (".docx", ".doc"):
        return extract_text_from_docx(path)
    elif ext in (".png", ".jpg", ".jpeg", ".tiff"):
        return extract_text_from_image(path)
    else:
        try:
            with open(path, "r", encoding="utf-8") as f:
                return f.read()
        except Exception as e:
            print(f"[extract_text_from_file] Error reading {path}: {e}")
            return ""
