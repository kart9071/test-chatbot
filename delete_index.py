from opensearchpy import OpenSearch

client = OpenSearch(
    hosts=[{"host": "localhost", "port": 9200}],
    http_compress=True
)

INDEX_NAME = "text_vector_index"

# Check if index exists
if client.indices.exists(index=INDEX_NAME):
    client.indices.delete(index=INDEX_NAME)
    print(f"✅ Index '{INDEX_NAME}' deleted successfully.")
else:
    print(f"ℹ️ Index '{INDEX_NAME}' does not exist.")
