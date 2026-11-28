from cosine_calculation import recommend_articles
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

        query_text = input("Type in your search query")

        if input == "quit" or input == "q" or input == "Quit":
            print("Thank you for using Reks' article search")
            break

        query_embedding = embed_query(query_text)

        recommendations = recommend_articles(
            articles, query_embedding, article_embeddings)

        print(f"Here are your recommendations: \n{recommendations}")


# Make the script executable from the terminal
if __name__ == "__main__":
    main()
    

