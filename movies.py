"""Movie Recommender — by Shabd Vyas."""
import random, sys

MOVIES = {
    "action": ["Mad Max: Fury Road", "John Wick", "The Dark Knight", "Avengers: Endgame"],
    "comedy": ["3 Idiots", "Hera Pheri", "Superbad", "The Hangover"],
    "sci-fi": ["Interstellar", "Inception", "The Matrix", "Dune"],
    "drama": ["The Shawshank Redemption", "Forrest Gump", "Dangal", "Taare Zameen Par"],
    "horror": ["The Conjuring", "It", "A Quiet Place", "Tumbbad"],
}

def recommend(genre):
    movies = MOVIES.get(genre.lower())
    if not movies:
        print("Genres:", ", ".join(MOVIES)); return
    print("You should watch:", random.choice(movies))

if __name__ == "__main__":
    recommend(sys.argv[1] if len(sys.argv) > 1 else "sci-fi")
