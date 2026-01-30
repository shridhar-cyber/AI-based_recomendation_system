#  AI-Based Movie Recommendation System

## Project Overview

This project is an interactive AI-based movie recommendation system built with Python and Streamlit.  
It uses content-based filtering to suggest movies similar to the one a user likes, and displays poster images for a rich, visual experience.

Key features:
- Movie recommendations based on genres and description
- Cosine similarity for content matching
- Beautiful poster-based UI using Streamlit
- Lightweight and fast real-time recommendations

---

##  Tech Stack

-python 
-pandas and numpy – Data manipulation  
- Scikit-learn – TF-IDF vectorization & similarity computation  
- Streamlit – Web application interface  

---

## 📂 Project Structure

AI_Recommendation_System/
│
|- app.py 
|- recommender.py 
|- movies.csv 
|- requirements.txt 
|- README.md
|- .gitignore


# how to run locally:
1. clone repository
2. Create a virtual environment

   python -m venv venv

   venv\Scripts\activate  
3. Install dependencies

   pip install -r requirements.txt   

4. Run the Streamlit app

   streamlit run app.py

5. open link in Browser   