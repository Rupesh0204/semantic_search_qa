# search.py
# Handles semantic similarity search

from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


def semantic_search(query_embedding, doc_embeddings, doc_chunks, top_k=3):
    """
    Finds top-k most similar document chunks for a query.

    Args:
        query_embedding (np.ndarray)
        doc_embeddings (np.ndarray)
        doc_chunks (List[str])
        top_k (int)

    Returns:
        List[str]: Top-k relevant text chunks
    """
    similarities = cosine_similarity(
        [query_embedding],
        doc_embeddings
    )[0]

    top_indices = np.argsort(similarities)[-top_k:][::-1]

    return [doc_chunks[i] for i in top_indices]
