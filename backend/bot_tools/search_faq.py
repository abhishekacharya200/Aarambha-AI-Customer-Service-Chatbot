import logging
from .base import BaseTool

logger = logging.getLogger('chatbot')


class SearchFAQTool(BaseTool):
    name = 'search_faq'
    description = 'Search the FAQ knowledge base using RAG'

    def run(self, entities: dict, session_id: str) -> str:
        from rag.retriever import RAGRetriever
        query = entities.get('query', '') or entities.get('product_name', '')
        if not query:
            return ''
        try:
            retriever = RAGRetriever()
            chunks = retriever.retrieve(query, top_k=3)
            if not chunks:
                return ''
            return '\n\n'.join(chunks)
        except Exception as e:
            logger.warning(f'FAQ search failed: {e}')
            return ''
