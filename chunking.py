# chunking.py
# Responsible for splitting documents into smaller text chunks

def chunk_text(text, chunk_size=100, overlap=20):
    """
    Splits text into overlapping chunks.

    Args:
        text (str): Input document text
        chunk_size (int): Number of words per chunk
        overlap (int): Number of overlapping words between chunks

    Returns:
        List[str]: List of text chunks
    """
    words = text.split()
    chunks = []

    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk = words[start:end]
        chunks.append(" ".join(chunk))
        start = end - overlap

    return chunks


def chunk_documents(documents):
    """
    Applies chunking to a list of documents.

    Args:
        documents (List[str])

    Returns:
        List[str]: All chunks from all documents
    """
    all_chunks = []
    for doc in documents:
        doc_chunks = chunk_text(doc)
        all_chunks.extend(doc_chunks)

    return all_chunks
