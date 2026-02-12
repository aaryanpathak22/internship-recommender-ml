
 Project Structure

intern_recommendation_system/
│
├── app/
│   ├── main.py                # Entry point - runs recommendations
│   ├── ui.py                  # (Optional) UI/API integration
│
├── data/
│   ├── CLEANED_INTERNSHIPS.csv   # Internship dataset
│
├── models/                    # Reserved for ML model storage
│
├── notebooks/                 # Exploratory data analysis
│
├── saved_embeddings/          # Optional: precomputed TF-IDF vectors
│
├── src/
│   ├── preprocessing.py       # Dataset loading & text cleaning
│   ├── embedding_model.py     # TF-IDF embedding generator
│   ├── recommender.py         # Similarity ranking logic
│   ├── utils.py               # Helper functions
│
├── tests/                     # Unit tests (optional)
│
├── requirements.txt           # Project dependencies
├── README.md                  # Documentation

 Prerequisites

Python 3.9 – 3.11

pip installed

No GPU required



Create Virtual Environment

python -m venv venv
.\venv\Scripts\Activate.ps1



Install Dependencies

pip install -r requirements.txt

Run the Recommendation Engine

python -m app.main



Dataset Format Requirements

CSV must contain the following columns:

title
organization
location
skills
duration
stipend
source_link
type


It should be placed in:

data/CLEANED_INTERNSHIPS.csv



Integrating Into Another System

If a registration form already collects:

skills

location

Then call:

from app.main import setup
from src.recommender import recommend_internships

df, embeddings, vectorizer = setup()

recommendations = recommend_internships(
    user_skills, 
    user_location, 
    df, 
    embeddings, 
    vectorizer,
    top_k=10
)



Replace CSV file:

data/CLEANED_INTERNSHIPS.csv


Then rerun:

python -m app.main




