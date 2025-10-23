import duckdb
import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
import faiss
import json
from rag_agent import run_rag_agent

DB_FILE = "data/logs.duckdb"

# Load logs from DuckDB
conn = duckdb.connect(DB_FILE)
logs_df = conn.execute("SELECT * FROM logs_meta").fetchdf()
conn.close()

# Generate embeddings
model = SentenceTransformer('all-MiniLM-L6-v2')
logs_df['embedding_vec'] = list(model.encode(logs_df['message'], convert_to_numpy=True))

# Build FAISS index
embedding_dim = logs_df['embedding_vec'][0].shape[0]
index = faiss.IndexFlatL2(embedding_dim)
embeddings_matrix = np.stack(logs_df['embedding_vec'].to_numpy())
index.add(embeddings_matrix)

def hybrid_search(query, top_k=5):
    # Semantic search
    query_vec = model.encode([query])
    distances, indices = index.search(query_vec, top_k)

    # Retrieve corresponding logs
    results = logs_df.iloc[indices[0]].to_dict(orient='records')
    return results

# Example usage
if __name__ == "__main__":
    query = "Why did payment-service fail yesterday?"
    retrieved_logs = hybrid_search(query)
    result = run_rag_agent(retrieved_logs, query)
    print("=== RAG Agent Output ===")
    print(result)
