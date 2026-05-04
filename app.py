import streamlit as st
import pickle
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import CountVectorizer

@st.cache_resource
def load_model():
    movies = pickle.load(open('movies.pkl', 'rb'))
    cv = CountVectorizer(max_features=10000, stop_words='english')
    vectors = cv.fit_transform(movies['tags'].values.astype('U')).toarray()
    similarity = cosine_similarity(vectors)
    return movies, similarity

movies, similarity = load_model()

def recommend(movie_title):
    matches = movies[movies['title'] == movie_title]
    if matches.empty:
        return []
    movie_index = matches.index[0]
    distances = sorted(
        list(enumerate(similarity[movie_index])),
        reverse=True,
        key=lambda x: x[1]
    )
    return [movies.iloc[i[0]].title for i in distances[1:6]]

st.set_page_config(page_title="Movie Recommender", page_icon="🎬")
st.title("🎬 Movie Recommender")
st.write("Pick a movie and get 5 similar recommendations instantly.")

selected_movie = st.selectbox("Choose a movie:", movies['title'].values)

if st.button("Recommend"):
    results = recommend(selected_movie)
    if results:
        st.subheader("You might also like:")
        for i, title in enumerate(results, 1):
            st.write(f"**{i}.** {title}")
    else:
        st.error("Movie not found. Please try another title.")