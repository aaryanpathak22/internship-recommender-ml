from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import pandas as pd


def recommend_internships(skills, location, df, embeddings, vectorizer, top_k=10):
    """
    Recommends internships based on skills + preferred location
    using TF-IDF cosine similarity + soft location boosting.
    """

    # Convert skills input to string
    if isinstance(skills, list):
        skills = " ".join(skills)

    user_query = str(skills).lower().strip()

    # Convert user skills into TF-IDF vector
    user_vec = vectorizer.transform([user_query])

    # Calculate cosine similarity
    similarity_scores = cosine_similarity(user_vec, embeddings).flatten()

    # Soft location boosting
    if location:
        location = str(location).lower().strip()
        matches = df["location"].str.contains(location, na=False)
        similarity_scores = similarity_scores + (matches * 0.30)


    # Get top matching internships
    top_indices = np.argsort(similarity_scores)[::-1][:top_k]

    # Columns we prefer to return
    preferred_cols = [
        "title",
        "organization",
        "location",
        "skills",
        "duration",
        "stipend",
        "apply_by",
        "source_link",
        "type"
    ]

    # Keep only columns that actually exist in the dataset
    available_cols = [col for col in preferred_cols if col in df.columns]

    return df.iloc[top_indices][available_cols]
