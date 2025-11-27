import pytesseract
from PIL import Image
import pdfplumber
from docx import Document
import json

def read_cv_txt(file_path):
    """Lecture d'un fichier texte"""
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

def read_cv_pdf(file_path):
    """Lecture d'un fichier PDF"""
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text

def read_cv_docx(file_path):
    """Lecture d'un fichier docx"""
    doc = Document(file_path)
    return "\n".join([para.text for para in doc.paragraphs])

def read_cv_image(file_path):
    """Lecture d'une image/scan via OCR"""
    return pytesseract.image_to_string(Image.open(file_path), lang='fra')

def read_cv(file_path):
    """Détecte le format et lance le bon reader"""
    if file_path.endswith('.txt'):
        return read_cv_txt(file_path)
    elif file_path.endswith('.pdf'):
        return read_cv_pdf(file_path)
    elif file_path.endswith('.docx'):
        return read_cv_docx(file_path)
    elif file_path.endswith('.jpg') or file_path.endswith('.png'):
        return read_cv_image(file_path)
    else:
        raise Exception("Format de CV non pris en charge")



def parse_cv_flexible(cv_text):
    lines = [l.strip() for l in cv_text.split('\n') if l.strip() != '']
    data = {}
    # Nom/civilité
    data["nom"] = lines[0] if lines else ""
    # Titre/poste (2e ligne)
    data["poste"] = lines[1] if len(lines) > 1 else ""
    # Expériences (bloc après 'Expériences professionnelles')
    exp_idx = next((i for i, l in enumerate(lines) if "Expériences" in l), None)
    if exp_idx is not None:
        data["experiences"] = []
        for l in lines[exp_idx+1:]:
            if "recommandations" in l.lower() or "formations" in l.lower():
                break
            data["experiences"].append(l)
    # Recherche email
    import re
    m = re.search(r"[\w\.-]+@[\w\.-]+", cv_text)
    data["email"] = m.group(0) if m else ""
    # Recherche numéro de téléphone
    n = re.search(r"\+?\d[\d\s]{8,}", cv_text)
    data["telephone"] = n.group(0) if n else ""
    # Recherche permis
    data["permis"] = "Permis B" if "Permis B" in cv_text else ""
    # Extraction recommandations
    rec_idx = next((i for i, l in enumerate(lines) if "recommandations" in l.lower()), None)
    if rec_idx is not None:
        data["recommandations"] = lines[rec_idx]
    # Extraction formations
    f_idx = next((i for i, l in enumerate(lines) if "formation" in l.lower()), None)
    if f_idx:
        data["formations"] = lines[f_idx:]
    return data
