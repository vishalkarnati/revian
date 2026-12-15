from sqlalchemy.orm import Session

from app.features.rag.schemas.rag import RAGResponse, RAGSource

from app.providers.llm.factory import get_llm_provider
from app.features.semantic_search.services.semantic_search_service import SemanticSearchService


class RAGService:

    def __init__(self):
        self.semantic_search_service = SemanticSearchService()


    def build_sources(self, retrieved_chunks: list) -> list:

        sources = []

        for chunk in retrieved_chunks:

            source = RAGSource(
                document_name=chunk["document_name"],
                chunk_id=chunk["chunk_id"],
                page_number=chunk["page_number"],
                similarity_score=1 - float(chunk["distance"])
            )

            sources.append(source)

        return sources

    # Retrieving the context
    async def retrieve_context(
        self,
        db: Session,
        question: str,
        top_k: int = 5,
        conversation_id=None
    ):
        results = await self.semantic_search_service.search(
            db=db,
            query=question,
            top_k=top_k,
            conversation_id=conversation_id
        )

        return results


    # Building the context
    def build_context(self, retrieved_chunks: list) -> str:

        context_parts = []

        for index, chunk in enumerate(retrieved_chunks, start=1):

            context = f"""
                DOCUMENT CHUNK {index}

                Document ID: {chunk['document_id']}
                Chunk ID: {chunk['chunk_id']}
                Page Number: {chunk['page_number']}

                Content:
                {chunk['chunk_text']}
                """

            context_parts.append(context)

        return "\n".join(context_parts)


    # Building the prompt to send to LLM
    def build_prompt( self, question: str, context: str ) -> str:

        prompt = f"""
            You are Revian, a Revenue Intelligence Assistant.

            Answer the user's question using only the
            information provided in the retrieved context.

            RULES:

            1. Use only the provided context.
            2. Do not invent facts or make assumptions.
            3. If information is unavailable, clearly state that.
            4. If only part of the answer is available,
            answer that part and mention what is missing.
            5. Keep the answer clear and concise.

            RETRIEVED CONTEXT:

            {context}

            USER QUESTION:

            {question}

            Provide an accurate answer based on the context.
            """

        return prompt


    # Generate answer
    async def generate_answer( self, provider: str, prompt: str ) -> str:

        llm = get_llm_provider(provider)

        answer = await llm.generate(prompt)

        return answer


    # Main function:
    async def ask(
        self,
        db: Session,
        question: str,
        provider: str = "gemini",
        top_k: int = 5,
        conversation_id=None
    ) -> RAGResponse:

        # Step 1: Retrieve relevant document chunks
        retrieved_chunks = await self.retrieve_context(
            db=db,
            question=question,
            top_k=top_k,
            conversation_id=conversation_id
        )
        

        # Step 2: Handle empty search results
        if not retrieved_chunks:

            return RAGResponse(
                question=question,
                answer="I couldn't find relevant information in the available documents.",
                provider=provider,
                sources=[]
            )

        # Step 3: Construct context
        context = self.build_context(retrieved_chunks)


        # Step 4: Build RAG prompt
        prompt = self.build_prompt(
            question=question,
            context=context
        )


        # Step 5: Generate answer
        answer = await self.generate_answer(
            provider=provider,
            prompt=prompt
        )


        # Step 6: Extract source references
        sources = self.build_sources(retrieved_chunks)


        # Step 7: Return validated response
        return RAGResponse(
            question=question,
            answer=answer,
            provider=provider,
            sources=sources
        )