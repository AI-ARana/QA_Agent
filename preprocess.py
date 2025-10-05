import re
import nltk
from nltk.tokenize import sent_tokenize

nltk.download("punkt", quiet=True)

def clean_text(text: str) -> str:
    text = text.strip()
    text = re.sub(r"\s+", " ", text)
    return text

def split_sentences(text: str):
    return sent_tokenize(text)
