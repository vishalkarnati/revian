from uuid import UUID

from sqlalchemy.orm import Session

from app.features.hybrid_retrieval.services.hybrid_answer_generation_service import generate_hybrid_answer
from app.features.hybrid_retrieval.services.query_classification_service import classify_query
from app.features.rag.services.rag_service import RAGService
from app.features.sql_retrieval.services.sql_retrieval_service import retrieve_sql_data



class RetrievalOrchestratorService:

    def __init__(self):
        self.rag_service = RAGService()

    async def retrieve(
        self,
        question: str,
        provider: str,
        db: Session,
        conversation_id: UUID = None,
        top_k: int = 5,
        max_rows: int = 100
    ) -> dict:

        # STEP 1: Classify the user's question
        classification = await classify_query(
            question=question,
            provider=provider,
            db=db,
            conversation_id=conversation_id
        )

        # STEP 2: Handle clarification
        if classification.requires_clarification:

            return {
                "question": question,
                "retrieval_type": classification.retrieval_type,
                "scope": classification.scope,
                "requires_clarification": True,
                "answer": "Could you please clarify your question?",
                "sql_results": None,
                "rag_results": None,
                "provider": provider
            }

        # STEP 3: Initialize retrieval results
        sql_results = None
        rag_results = None

        retrieval_type = classification.retrieval_type

        # STEP 4: SQL retrieval
        if retrieval_type.value in ["sql", "hybrid"]:

            sql_results = await retrieve_sql_data(
                question=question,
                provider=provider,
                db=db,
                conversation_id=conversation_id,
                max_rows=max_rows
            )

        # STEP 5: RAG retrieval
        if retrieval_type.value in ["rag", "hybrid"]:

            rag_results = await self.rag_service.retrieve_context(
                db=db,
                question=question,
                top_k=top_k,
                conversation_id=conversation_id
            )

        # STEP 6: Generate final answer
        if retrieval_type.value == "none":

            answer = "This question does not require database or document retrieval."

        else:

            answer = await generate_hybrid_answer(
                question=question,
                sql_results=sql_results,
                rag_results=rag_results,
                provider=provider
            )

        # STEP 7: Return complete response
        return {
            "question": question,
            "retrieval_type": retrieval_type,
            "scope": classification.scope,
            "requires_clarification": False,
            "classification_reason": classification.reason,
            "sql_results": sql_results,
            "rag_results": rag_results,
            "answer": answer,
            "provider": provider
        }