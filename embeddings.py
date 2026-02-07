# embeddings.py
# Generates sentence embeddings using Sentence-Transformers

from sentence_transformers import SentenceTransformer

# Load model once (important for performance)
model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embeddings(text_chunks):
    """
    Generates embeddings for text chunks.

    Args:
        text_chunks (List[str])

    Returns:
        numpy.ndarray: Embeddings matrix
    """
    embeddings = model.encode(text_chunks, convert_to_tensor=False)
    return embeddings
