# main.py
# End-to-end Semantic Search + Q&A pipeline

from data import DOCUMENTS
from chunking import chunk_documents
from embeddings import generate_embeddings, model
from search import semantic_search
from qa import generate_answer


def ask_question(question):
    # Step 1: Chunk documents
    chunks = chunk_documents(DOCUMENTS)

    # Step 2: Generate embeddings for documents
    doc_embeddings = generate_embeddings(chunks)

    # Step 3: Generate embedding for query
    query_embedding = model.encode(question, convert_to_tensor=False)

    # Step 4: Semantic search
    top_chunks = semantic_search(
        query_embedding,
        doc_embeddings,
        chunks,
        top_k=3
    )

    # Step 5: Generate answer
    answer = generate_answer(question, top_chunks)

    return answer


if __name__ == "__main__":
    question = "What is a transformer model?"
    answer = ask_question(question)

    print("\nQUESTION:")
    print(question)

    print("\nANSWER:")
    print(answer)
