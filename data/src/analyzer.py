from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def find_similar_complaints(complaints):
    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(complaints)

    similarity = cosine_similarity(matrix)

    return similarity
