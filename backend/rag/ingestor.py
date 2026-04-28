import uuid
import logging
from .embedder import embed_batch
from .vector_store import get_collection

logger = logging.getLogger('chatbot')


class DocumentIngestor:
    def ingest(self, documents: list[dict]):
        """
        documents: list of {'title': str, 'content': str}
        """
        collection = get_collection()
        texts = [f"{d['title']}\n{d['content']}" for d in documents]
        ids = [str(uuid.uuid4()) for _ in documents]
        embeddings = embed_batch(texts)
        metadatas = [{'title': d['title']} for d in documents]

        collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=texts,
            metadatas=metadatas,
        )
        logger.info(f'Ingested {len(documents)} documents into vector store')
        return len(documents)
