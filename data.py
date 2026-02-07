# data.py
# This file contains sample documents that act as our knowledge base

DOCUMENTS = [
    """
    Transformers are a type of neural network architecture introduced in 2017.
    They are based on the self-attention mechanism and process text in parallel,
    unlike RNNs which process sequentially.
    Transformers are widely used in NLP tasks such as translation, summarization,
    question answering, and text generation.
    """,

    """
    BERT stands for Bidirectional Encoder Representations from Transformers.
    It is an encoder-only transformer model designed for understanding text.
    BERT is commonly used for tasks like text classification, sentiment analysis,
    and question answering.
    """,

    """
    GPT is a decoder-only transformer model trained using causal language modeling.
    It is designed for text generation tasks such as chatbots, content creation,
    and code generation.
    """,

    """
    Sentence Transformers are models designed to create dense vector embeddings
    for sentences and paragraphs. These embeddings are useful for semantic search,
    similarity comparison, clustering, and retrieval-augmented generation systems.
    """
]
