import logging
from .embedder import embed
from .vector_store import get_collection

logger = logging.getLogger('chatbot')


class RAGRetriever:
    def retrieve(self, query: str, top_k: int = 3) -> list[str]:
        try:
            collection = get_collection()
            if collection.count() == 0:
                return []
            query_embedding = embed(query)
            results = collection.query(
                query_embeddings=[query_embedding],
                n_results=min(top_k, collection.count()),
            )
            return results['documents'][0] if results['documents'] else []
        except Exception as e:
            logger.error(f'RAG retrieval error: {e}', exc_info=True)
            return []
