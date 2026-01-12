import re
import spacy

# Load English NLP model
nlp = spacy.load("en_core_web_sm")

def clean_text(text: str) -> str:
    """
    Clean and preprocess text:
    - lowercase
    - remove punctuation & numbers
    - lemmatize
    - remove stopwords
    """

    # Lowercase
    text = text.lower()

    # Remove special characters & numbers
    text = re.sub(r"[^a-z\s]", " ", text)

    # Process with spaCy
    doc = nlp(text)

    tokens = []
    for token in doc:
        if token.is_stop:
            continue
        if token.is_punct:
            continue
        if len(token.text) <= 2:
            continue

        tokens.append(token.lemma_)

    return " ".join(tokens)
