import pandas as pd

def load_dataset(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    return df


def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cleans and normalizes dataset & ensures required columns exist.
    Creates combined_text even if some fields are missing.
    """

    # Standardize column names
    df.columns = df.columns.str.lower().str.replace(" ", "_")

    # Rename if dataset uses skills_required instead of skills
    if "skills_required" in df.columns:
        df = df.rename(columns={"skills_required": "skills"})

    # If no skills column exists, create empty
    if "skills" not in df.columns:
        df["skills"] = ""

    # If no location column exists, create empty
    if "location" not in df.columns:
        df["location"] = ""

    # Identify best possible description field
    description_col = None
    possible_descriptions = ["description", "about", "details", "about_internship", "info"]

    for col in possible_descriptions:
        if col in df.columns:
            description_col = col
            break

    # If none found, create placeholder
    if not description_col:
        df["description"] = ""
        description_col = "description"

    # Fill missing values
    df = df.fillna("")

    # Normalize text columns
    for col in ["title", "organization", "skills", "location", description_col]:
        df[col] = df[col].astype(str).str.lower().str.strip()

    # Build combined text dynamically
    df["combined_text"] = (
        df["title"] + " "
        + df["organization"] + " "
        + df[description_col] + " "
        + df["skills"]
    )

    return df
