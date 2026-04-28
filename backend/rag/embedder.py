import logging

logger = logging.getLogger('chatbot')

_model = None


def get_embedder():
    global _model
    if _model is None:
        from sentence_transformers import SentenceTransformer
        _model = SentenceTransformer('all-MiniLM-L6-v2')
        logger.info('Embedding model loaded')
    return _model


def embed(text: str) -> list[float]:
    model = get_embedder()
    return model.encode(text).tolist()


def embed_batch(texts: list[str]) -> list[list[float]]:
    model = get_embedder()
    return model.encode(texts).tolist()
