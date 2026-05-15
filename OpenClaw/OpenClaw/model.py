import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
movies = pd.read_csv('movies.csv')
ratings = pd.read_csv('ratings.csv')

# Gabungkan data
data = pd.merge(ratings, movies, on='movieId')

# Buat matrix
movie_matrix = data.pivot_table(
    index='title',
    columns='userId',
    values='rating'
).fillna(0)

# Hitung similarity
similarity = cosine_similarity(movie_matrix)

similarity_df = pd.DataFrame(
    similarity,
    index=movie_matrix.index,
    columns=movie_matrix.index
)

# Fungsi rekomendasi
def rekomendasi(film):
    # Cek apakah film ada di dalam matrix
    if film not in similarity_df.columns:
        return [] # Kembalikan list kosong kalau film gak ketemu

    # Ambil skor kemiripan
    similar_scores = similarity_df[film].sort_values(ascending=False)
    
    return similar_scores.iloc[1:6].index.tolist()