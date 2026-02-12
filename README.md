#  Internship Recommender ML Engine

A modular machine learning recommendation engine designed to match candidates with relevant internships based on skills, preferences, location, and job descriptions.
This repository contains only the ML recommendation module, intended to be integrated into a larger full-stack internship recommendation platform.

---

##  Project Purpose

This repository implements the core recommendation engine that powers an internship matching system.
It does NOT include the final user-facing application.  
Instead, it provides the machine learning logic and embedding-based similarity framework that will be integrated into another full-fledged internship recommendation system.

---

##  Key Features

- Internship data preprocessing pipeline
- Text normalization and cleaning
- Embedding-based similarity matching
- Skill and preference-aware recommendation logic
- Location-aware filtering
- Precomputed embedding storage
- Modular architecture for backend integration
- Unit testing for model reliability

---

##  Architecture Overview
1. Internship dataset preprocessing
2. Text embedding generation for job descriptions
3. Candidate preference vector construction
4. Similarity-based ranking mechanism
5. Top-N internship recommendations

---



## Project Structure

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

---


## Prerequisites

Python 3.9 – 3.11

pip installed

No GPU required



Create Virtual Environment

python -m venv venv
.\venv\Scripts\Activate.ps1

---


## Install Dependencies

pip install -r requirements.txt

Run the Recommendation Engine

python -m app.main

---


## Dataset Format Requirements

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

---

## ##  Designed for Integration

The following folders:

- `models/`
- `notebooks/`
- `saved_embeddings/`
- `tests/`

are part of a larger internship recommendation platform and will be integrated into a full-fledged application layer in a separate project.

This repository focuses exclusively on the machine learning recommendation engine.

---






