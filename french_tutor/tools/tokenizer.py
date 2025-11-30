import re


def simple_sentence_split(text: str):
    # naive split — replace with more robust library (spacy/fr_core_news)
    return [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]


def normalize_text(text: str) -> str:
    return " ".join(text.split()).strip()
