Get Matching Person Names
🔍 Overview

This project implements a Name Matching System that intelligently finds the most similar person names from a dataset when a user inputs a name.
It uses AI-based string similarity to identify likely matches — ideal for applications like data cleaning, deduplication, and user identity verification.

🧠 Objective

To build a smart algorithm that compares input names with a dataset and returns:

Best Match — the most similar name.

Ranked Matches — a list of similar names with similarity scores.

⚙️ Tech Stack

Python 3.10+

fuzzywuzzy or rapidfuzz — for string similarity comparison

difflib / Levenshtein / Sentence Transformers (optional enhancements)

Streamlit (optional) — for a simple UI 



Installation Steps

1. Clone or Create Folder

    mkdir AIML-Projects
    cd Task1


2. Create Virtual Environment

     python -m venv venv 

3. Install Dependencies
    Create a file requirements.txt and add:

    fuzzywuzzy
    python-Levenshtein
    streamlit 


4. Then install:

    pip install -r requirements.txt

5. How It Works

Store a dataset of names — e.g.

names = ["Geetha", "Gita", "Gitu", "Sita", "Seetha", "Geetanjali", "Kavitha", ...]


User inputs a name → example: "Getha"

System compares input with each name using similarity ratio.

Returns the top matches ranked by score. 


 Features

✅ Intelligent name similarity detection
✅ Ranking by confidence score
✅ Works locally (no API keys)
✅ Extensible for large datasets or fuzzy search systems