import os
from opensearchpy import OpenSearch
from sentence_transformers import SentenceTransformer
import tiktoken

# === CONFIGURATION ===
FOLDER_PATH = "texts"
INDEX_NAME = "text_vector_index"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
CHUNK_SIZE_TOKENS = 200
CHUNK_OVERLAP_TOKENS = 40

# === CONNECT TO OPENSEARCH ===
client = OpenSearch(
    hosts=[{"host": "localhost", "port": 9200}],
    http_compress=True
)

# === CREATE INDEX WITH CORRECT VECTOR MAPPING ===
if not client.indices.exists(index=INDEX_NAME):
    index_body = {
        "settings": {
            "index": {"knn": True}
        },
        "mappings": {
            "properties": {
                "content": {"type": "text"},
                "embedding": {
                    "type": "knn_vector",
                    "dimension": 384,
                    "method": {
                        "name": "hnsw",
                        "engine": "nmslib",
                        "space_type": "cosinesimil"
                    }
                },
                "source_file": {"type": "keyword"},
                "chunk_id": {"type": "integer"},
                "token_count": {"type": "integer"}
            }
        }
    }
    client.indices.create(index=INDEX_NAME, body=index_body)
    print(f"✅ Created index: {INDEX_NAME}")
else:
    print(f"ℹ️ Index '{INDEX_NAME}' already exists.")

# === INITIALIZE EMBEDDING MODEL ===
model = SentenceTransformer(EMBEDDING_MODEL)
enc = tiktoken.get_encoding("cl100k_base")

# === HELPER: Chunk text with overlap ===
def chunk_text(text, chunk_size, overlap):
    tokens = enc.encode(text)
    chunks = []
    start = 0
    while start < len(tokens):
        end = min(start + chunk_size, len(tokens))
        chunk_tokens = tokens[start:end]
        chunk_content = enc.decode(chunk_tokens)
        chunks.append((chunk_content, len(chunk_tokens)))
        start += chunk_size - overlap
    return chunks

# === LOAD AND ADD FILES ===
for filename in os.listdir(FOLDER_PATH):
    if filename.endswith(".txt"):
        file_path = os.path.join(FOLDER_PATH, filename)
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read().strip()

        chunks = chunk_text(text, CHUNK_SIZE_TOKENS, CHUNK_OVERLAP_TOKENS)
        for i, (chunk_content, token_count) in enumerate(chunks):
            embedding = model.encode(chunk_content).tolist()
            doc = {
                "content": chunk_content,
                "embedding": embedding,
                "source_file": filename,
                "chunk_id": i,
                "token_count": token_count
            }
            client.index(index=INDEX_NAME, body=doc)
        print(f"✅ Indexed {filename} ({len(chunks)} chunks)")
