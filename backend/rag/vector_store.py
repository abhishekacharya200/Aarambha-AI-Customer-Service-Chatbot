import logging
import os
from pathlib import Path
import chromadb
from chromadb.config import Settings
from django.conf import settings

logger = logging.getLogger('chatbot')

_client = None
_collection = None


def get_collection():
    global _client, _collection
    if _collection is None:
        persist_dir = Path(getattr(settings, 'BASE_DIR', Path(__file__).resolve().parent.parent.parent)) / 'chroma_db'
        persist_dir.mkdir(parents=True, exist_ok=True)
        _client = chromadb.PersistentClient(
            path=str(persist_dir),
            settings=Settings(anonymized_telemetry=False),
        )
        _collection = _client.get_or_create_collection(
            name='knowledge_base',
            metadata={'hnsw:space': 'cosine'},
        )
        logger.info(f'ChromaDB collection loaded from {persist_dir} with {_collection.count()} documents')
    return _collection
