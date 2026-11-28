from semantic_search import recommend_articles
from embedding import embed_query, articles, article_embeddings

def main():
    '''
    Main function that makes the script executable
    '''
    print("---------------------------------------------------")
    print("Welcome to Reks' article search. Type quit to exit.")
    print("---------------------------------------------------")
    
    # Create a loop allowing users to insert multiple queries through the terminal
    while True:
        query_text = input("Type in your search query: ").strip()

        if query_text.lower() in ("quit", "q"):
            print("Thank you for using Reks' article search")
            break

        if not query_text:
            continue

        query_embedding = embed_query(query_text)

        recommendations = recommend_articles(
            articles, query_embedding, article_embeddings
        )

        print("\nHere are your recommendations:")
        for i, headline in enumerate(recommendations, start=1):
            print(f"  {i}. {headline}")
        print()


# Make the script executable from the terminal
if __name__ == "__main__":
    main()
