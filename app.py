import streamlit as st
import pandas as pd
from recommender import recommend_movies

st.set_page_config(page_title="AI Movie Recommendation System")
st.title("🎬 AI-Based Movie Recommendation System")

# Load dataset ONLY for UI
movies = pd.read_csv("movies.csv")
movies.rename(columns={
    "Series_Title": "title",
    "Genre": "genres",
    "Overview": "overview"
}, inplace=True)

movie_name = st.selectbox(
    "Choose a movie you like:",
    movies["title"].values
)

if st.button("Recommend"):
    recommendations = recommend_movies(movie_name)

    if recommendations:
        st.subheader("Recommended Movies:")
        for movie in recommendations:
            st.write("👉", movie)
    else:
        st.error("Movie not found!")
