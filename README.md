# 🎬 Movie Recommender System

A content-based movie recommender system built with Python and Streamlit. Enter a movie title and get 5 similar recommendations instantly.

## How It Works

The model combines each movie's genre and overview into a single text feature, vectorizes it using `CountVectorizer`, and computes cosine similarity between all movies. The top 5 most similar movies are returned as recommendations.

## Tech Stack

- Python 3.10
- Streamlit
- scikit-learn
- pandas & numpy

## Project Structure

```
movie-recommender/
├── app.py               # Streamlit app
├── MoviesRec.ipynb      # Model training notebook
├── movies.pkl           # Processed movie data
├── movies.csv           # Raw dataset
└── requirements.txt     # Dependencies
```

## Run Locally

1. **Clone the repo**
   ```bash
   git clone https://github.com/OmamaJalalx/Movie-Recommendation-System.git
   cd Movie-Recommendation-System
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the notebook** to generate `movies.pkl`
   ```bash
   jupyter notebook MoviesRec.ipynb
   ```

5. **Launch the app**
   ```bash
   python -m streamlit run app.py
   ```

## Notes

- Use `python -m streamlit run app.py` instead of `streamlit run app.py` to avoid numpy version conflicts.
- The similarity matrix is computed at runtime on first load and cached automatically.