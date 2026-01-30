import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
movies = pd.read_csv("movies.csv")

# Normalize column names
movies.rename(columns={
    "Series_Title": "title",
    "Genre": "genres",
    "Overview": "overview"
}, inplace=True)

# Validate required columns
required_columns = {"title", "genres", "overview"}
if not required_columns.issubset(movies.columns):
    raise ValueError(
        f"Dataset must contain {required_columns}, "
        f"but found {set(movies.columns)}"
    )

# Feature engineering
movies["combined_features"] = movies["genres"] + " " + movies["overview"]

# Vectorization
vectorizer = TfidfVectorizer(stop_words="english")
feature_vectors = vectorizer.fit_transform(movies["combined_features"])

# Similarity matrix
similarity_matrix = cosine_similarity(feature_vectors)

# Recommendation function
def recommend_movies(movie_title, num_recommendations=5):
    if movie_title not in movies["title"].values:
        return []

    index = movies[movies["title"] == movie_title].index[0]
    scores = list(enumerate(similarity_matrix[index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    return [movies.iloc[i[0]]["title"] for i in scores[1:num_recommendations + 1]]
