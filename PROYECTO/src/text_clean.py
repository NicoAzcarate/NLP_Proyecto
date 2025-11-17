"""
Limpieza básica de texto y detección de idioma.
"""
import re
from langdetect import detect, DetectorFactory
DetectorFactory.seed = 42

def basic_clean(text: str) -> str:
    if text is None:
        return ""
    t = text.strip()
    
    t = re.sub(r"\s+", " ", t)            
    t = t.replace("\u200b", "")           
    return t

def detect_lang(text: str) -> str:
    t = (text or "").strip()
    if not t:
        return "und"
    try:
        return detect(t)
    except Exception:
        return "und"
