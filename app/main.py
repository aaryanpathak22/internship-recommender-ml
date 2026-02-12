import numpy as np
from src.preprocessing import load_dataset, clean_dataset
from src.embedding_model import generate_embeddings
from src.recommender import recommend_internships

DATA_PATH = "data/CLEANED_INTERNSHIPS.csv"


def setup():
    df = load_dataset(DATA_PATH)
    df = clean_dataset(df)
    embeddings, vectorizer = generate_embeddings(df)
    return df, embeddings, vectorizer


if __name__ == "__main__":
    df, embeddings, vectorizer = setup()

    # Example input (replace with extracted form data later)
    skills = ["python", "sql", "data analysis"]
    location = "bangalore"

    results = recommend_internships(skills, location, df, embeddings, vectorizer, top_k=10)

    print("\n✅ Recommended Internships:\n")
    print(results.to_string(index=False))
