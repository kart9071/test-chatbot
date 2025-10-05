from opensearchpy import OpenSearch
from sentence_transformers import SentenceTransformer
import numpy as np

# === CONFIGURATION ===
INDEX_NAME = "text_vector_index"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# === CONNECT TO OPENSEARCH ===
client = OpenSearch(
    hosts=[{"host": "localhost", "port": 9200}],
    http_compress=True
)

# === LOAD EMBEDDING MODEL ===
model = SentenceTransformer(EMBEDDING_MODEL)

# === COMBINED SEMANTIC + KEYWORD SEARCH FUNCTION ===
def combined_search(query, top_k):
    # Convert query to embedding
    query_vector = model.encode(query).tolist()

    # Combined query: kNN + keyword
    body = {
        "size": top_k,
        "query": {
            "bool": {
                "should": [
                    {   # Keyword search
                        "match": {
                            "content": {
                                "query": query,
                                "operator": "and"
                            }
                        }
                    },
                    {   # Semantic search via kNN
                        "knn": {
                            "embedding": {
                                "vector": query_vector,
                                "k": top_k
                            }
                        }
                    }
                ]
            }
        },
        "_source": ["content", "source_file", "chunk_id", "token_count"]
    }

    response = client.search(index=INDEX_NAME, body=body)
    hits = response["hits"]["hits"]

    print(f"\n🔍 Top {top_k} results for query: '{query}'\n")
    for i, hit in enumerate(hits, start=1):
        score = hit["_score"]
        content = hit["_source"]["content"]
        source = hit["_source"]["source_file"]
        print(f"--- Result {i} (Score: {score:.4f}, File: {source}) ---")
        print(content[:500] + "...\n")


# === RUN SEARCH LOOP ===
if __name__ == "__main__":
    while True:
        user_query = input("\nEnter your query (or type 'exit' to quit): ")
        if user_query.lower() == "exit":
            print("Exiting search.")
            break
        combined_search(user_query, top_k=1)
