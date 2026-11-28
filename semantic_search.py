from scipy.spatial import distance
import numpy as np

def find_n_closest(query_vector, embeddings, n=3):
    '''
    Calculates the distance between the embeddings/vector of a search query,
    and the article embeddings to return the embeddings with the most similar
    semantic meaning.

    Args:
      query_vector (np.ndarray): An array with the search term's embeddings
      embeddings (np.ndarray): Arrays with the embeddings of all articles in the collection
      n (int): The number of relevant vectors and articles to return
    '''
    distances = []
    for index, embedding in enumerate(embeddings):
        dist = distance.cosine(query_vector, embedding)
        distances.append({"distance": dist, "index": index})

    distances_sorted = sorted(distances, key=lambda x: x["distance"])
    return distances_sorted[:n]

def recommend_articles(articles, query_vector, embeddings, n=3):
    '''
    Perform cosine distance calculation and return the article headlines
    '''
    hits = find_n_closest(query_vector, embeddings, n=n)

    recommended_articles = []
    for hit in hits:
        article = articles[hit['index']]
        recommended_articles.append(article['headline'])
    
    return recommended_articles
