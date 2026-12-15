from fastapi import FastAPI

from app.features.business_data.api.customer_routes import router as customer_router
from app.features.document_ingestion.api.document_routes import router as document_router
from app.api.routes.ai_router import router as ai_router
from app.features.document_ingestion.api.embedding_router import router as embedding_router
from app.features.semantic_search.api.semantic_search_router import router as semantic_search_router
from app.features.rag.api.rag import router as rag_router
from app.features.sql_retrieval.api.sql import router as sql_router
from app.features.conversations.api.conversation_routes import router as conversation_router


app = FastAPI(
    title="Revian - Revenue Intelligence Platform",
    description="Enterprise Revenue Intelligence API",
    version="1.0.0"
)


# Root endpoint
@app.get("/")
def root():

    return {
        "message": "Welcome to Revian Revenue Intelligence Platform",
        "status": "Running"
    }


# Register API Routers

# 1. Customer Router
app.include_router(customer_router, prefix="/api/v1")

# 2. AI Models Router
app.include_router(ai_router, prefix="/api/v1")

# 3. Documents Insertion Router 
app.include_router(document_router, prefix="/api/v1")

# 4. Embedding Creation Router
app.include_router(embedding_router)

# 5. Semantic search Router
app.include_router(semantic_search_router)

# 6. RAG Router
app.include_router(rag_router)

# 7. NL to SQL to NL 
app.include_router(sql_router)

# 8. Conversation Router
app.include_router(conversation_router)