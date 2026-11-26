from scipy.spatial import distance
import numpy as np

def find_n_closest(query_vector, embeddings, n=3):
    '''
    Calculates the distance between the embeddings/vector of an search query,
    and the article embeddings to return the embeddings with the most similar
    semantic meaning.

    Args:
      query_vector(np array): An array with the search term's embeddings
      embeddings(np array): Arrays with the embeddings of all articles in the collection,
      n(int): The amount of relevant vectors and articles to return
    '''
    for index, embedding in enumerate(embeddings):
        distances = []
        dist = cosine.distance(query_vector, embedding)
        distances.append({"distance": dist, "index": index)

    distances_sorted = sorted(distances, key=lambda x: x["index"])[0:3]
    return distances_sorted[0:n]

def recommend_articles(articles, query_vector, embeddings):
    '''
    Perform cosine distance calculation and return the article headlines
    '''
    hits = find_n_closest(query_vector, embeddings)

    recommended_articles = []

    for hit in hits:
        article = articles[hit['index']]
        recommended_articles.append(article['headline'])
    
    return recommend_articles
    
        
        