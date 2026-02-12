from sklearn.feature_extraction.text import TfidfVectorizer
from scipy.sparse import csr_matrix
import pandas as pd


def generate_embeddings(df: pd.DataFrame):
    """
    Generates TF-IDF embeddings for internship dataset.
    Returns both embeddings + trained vectorizer.
    """

    vectorizer = TfidfVectorizer(stop_words="english")
    embeddings = vectorizer.fit_transform(df["combined_text"])

    return embeddings, vectorizer
