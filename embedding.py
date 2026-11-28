from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv
import json
import Pathlib

# Load environmental credential to access EmbeddingGemma 
load_dotenv()

os.getenv("HF_TOKEN")

embedding_model = SentenceTransformer("google/embeddinggemma-2")

# Define higher level functions for embedding texts and queries
def embed_articles(article_texts):
    '''
    Embeds a list of articles and returns a list of np array embeddings
    '''
    return embedding_model.encode_document(article_texts)

def embed_query(query_text):
    '''
    Embeds a single query and returns a np array with the embedding for the query
    '''
    return embedding_model.encode_query(query_text)

# Fetch the articles from the json file
json_path = Pathlib.Path(__file__).parent / "articles.json"

with open(json_path, "r", encoding="utf-8") as f:
    articles = json.load(f)

# Prepare the articles for embedding
def create_article_text(article):
    '''
    Turns a dictionary of article information into embeddable text.

    Args: 
      article(dict): A dictionary with keys to the headline, topic and keywords.
    
    Returns:
      An embeddable string.
    '''

    return f'''
    Headline: {article['headline']},
    Topic: {article['topic']},
    Keywords: {", ".join(article["keywords"])}
    '''

article_texts = [create_article_text(article) for article in articles]

# Embed the articles
article_embeddings = embed_articles(article_texts)