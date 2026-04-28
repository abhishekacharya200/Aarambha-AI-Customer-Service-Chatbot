# Aarambha AI Customer Service Chatbot

An intelligent, RAG-powered customer service assistant built with Django REST Framework and React. It features real-time intent classification, vector-based document retrieval (ChromaDB), and LLM-synthesized responses for accurate, context-aware customer support.

## Features

- **Intent Classification**: Hybrid heuristic + Gemini LLM-based NLU for robust intent detection (FAQ, TrackOrder, CancelOrder, RefundRequest, Escalate, Greeting)
- **RAG Pipeline**: Ingest custom documents into a ChromaDB vector store; retrieved context is fed to Gemini for natural-language answers
- **Multi-turn Conversations**: Context-aware dialogue with session history management
- **Tool Dispatching**: Modular tool system for order lookup, FAQ search, and human escalation
- **Analytics**: Conversation tracking and intent analytics
- **Real-time Ready**: WebSocket support via Django Channels + Redis
- **Modern UI**: React 19 + Tailwind CSS chat interface

## Architecture

```
User Message
    → NLU Service (Intent + Entities)
    → Intent Router (selects tool)
    → Tool Dispatcher (e.g., search_faq, fetch_order)
    → RAG Retriever (ChromaDB + Sentence Transformers)
    → Response Generator (Gemini LLM with retrieved context)
    → User Reply
```

## Monorepo Structure

```
customer_service_assistance/
├── backend/                 # Django + DRF API
│   ├── config/              # Settings, URLs, WSGI/ASGI
│   ├── gateway/             # Sessions, auth, webhooks
│   ├── nlu/                 # Intent classification service
│   ├── orchestrator/        # Chat flow, router, dispatcher
│   ├── bot_tools/           # Tool implementations (FAQ, orders, escalate)
│   ├── rag/                 # Vector store, embedder, retriever, ingestor
│   ├── response_gen/        # LLM client and prompt builder
│   ├── analytics/           # Conversation analytics
│   └── chroma_db/           # ChromaDB persistence (gitignored)
├── frontend/                # React + Vite chat UI
│   ├── src/components/      # Chat, layout, UI components
│   ├── src/pages/           # Route pages
│   ├── src/api/             # API client functions
│   └── src/store/           # Zustand state management
└── .gitignore
```

## Backend (Django)

### Tech Stack

- Django + Django REST Framework
- Channels + Redis (WebSocket/real-time foundations)
- Celery (background task foundations)
- ChromaDB + Sentence Transformers (`all-MiniLM-L6-v2`) for RAG
- Google Gemini for NLU and response generation
- drf-spectacular (OpenAPI/Swagger)
- SQLite default (PostgreSQL ready for orders DB)

### Setup

#### 1. Create and activate Python environment

```bash
cd customer_service_assistance
python3 -m venv .venv
source .venv/bin/activate
```

#### 2. Install dependencies

```bash
cd backend
pip install django djangorestframework django-cors-headers djangorestframework-simplejwt redis django-redis channels channels-redis google-generativeai sentence-transformers chromadb psycopg2-binary celery python-decouple whitenoise django-filter drf-spectacular
```

#### 3. Configure environment

Create `backend/.env`:

```env
DEBUG=True
SECRET_KEY=django-insecure-change-this-in-production-use-a-long-random-string
ALLOWED_HOSTS=localhost,127.0.0.1

DATABASE_URL=sqlite:///db.sqlite3
REDIS_URL=redis://127.0.0.1:6379/0

GEMINI_API_KEY=your-gemini-api-key-here

CORS_ALLOWED_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
```

#### 4. Run migrations

```bash
python3 manage.py migrate
```

#### 5. Ingest RAG documents

The project includes a default knowledge base (store policies, products, delivery info). Ingest them into ChromaDB:

```bash
python3 manage.py ingest_docs
```

To ingest custom documents from a JSON file:

```bash
python3 manage.py ingest_docs --file path/to/docs.json
```

JSON format:

```json
[
  {
    "title": "Document Title",
    "content": "Document content here..."
  }
]
```

#### 6. Start the backend server

```bash
python3 manage.py runserver 127.0.0.1:8000
```

### Backend API Endpoints

Base URL: `http://127.0.0.1:8000`

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/chat/` | Send a chat message |
| GET | `/api/v1/chat/sessions/<id>/history/` | Get session history |
| DELETE | `/api/v1/chat/sessions/<id>/` | Close a session |
| POST | `/api/v1/chat/webhooks/telegram/` | Telegram webhook |
| POST | `/api/v1/chat/webhooks/whatsapp/` | WhatsApp webhook |
| GET | `/api/v1/analytics/summary/` | Analytics summary |
| POST | `/api/v1/rag/ingest/` | Ingest RAG documents (admin) |
| GET | `/api/schema/` | OpenAPI schema |
| GET | `/api/docs/` | Swagger UI |

## Frontend (React + Vite)

### Tech Stack

- React 19 + React Router
- TanStack Query
- Zustand
- Tailwind CSS
- Axios

### Setup

#### 1. Install dependencies

```bash
cd customer_service_assistance/frontend
npm install
```

#### 2. Configure environment

Create `frontend/.env`:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000/api/v1
VITE_WS_BASE_URL=ws://127.0.0.1:8000/ws
VITE_APP_NAME=AarambhaBot
```

#### 3. Run dev server

```bash
npm run dev
```

Frontend runs at `http://127.0.0.1:5173`.

## Development Workflow

Run backend and frontend in separate terminals:

**Terminal 1 — Backend:**

```bash
cd customer_service_assistance/backend
source ../.venv/bin/activate
python3 manage.py runserver 127.0.0.1:8000
```

**Terminal 2 — Frontend:**

```bash
cd customer_service_assistance/frontend
npm run dev
```

## RAG / Knowledge Base

The chatbot uses a Retrieval-Augmented Generation pipeline:

1. **Ingestion**: `python3 manage.py ingest_docs` embeds documents with `all-MiniLM-L6-v2` and stores them in ChromaDB.
2. **Retrieval**: When a user asks an FAQ-classified question, `RAGRetriever` performs similarity search on the vector store.
3. **Synthesis**: Retrieved chunks are injected into the Gemini prompt via `<retrieved_information>` tags, and the LLM generates a natural, conversational answer.

## Environment Variables Reference

| Variable | Description | Default |
|----------|-------------|---------|
| `DEBUG` | Django debug mode | `False` |
| `SECRET_KEY` | Django secret key | *(required)* |
| `ALLOWED_HOSTS` | Comma-separated hosts | `localhost` |
| `REDIS_URL` | Redis connection URL | `redis://127.0.0.1:6379/0` |
| `GEMINI_API_KEY` | Google Gemini API key | *(required)* |
| `GEMINI_MODEL` | Gemini model name | `gemini-flash-latest` |
| `CORS_ALLOWED_ORIGINS` | Allowed frontend origins | `http://localhost:5173` |

## Notes

- Vite dev server proxies `/api` and `/ws` to Django.
- The default database is SQLite (`backend/db.sqlite3`).
- ChromaDB data is stored in `backend/chroma_db/` and is gitignored.
- For production, configure PostgreSQL as the primary database and set up a proper WSGI/ASGI server.

