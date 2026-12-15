from app.services.llm_providers_services.factory import get_llm_provider


async def generate_hybrid_answer(
    question: str,
    sql_results: dict = None,
    rag_results: list = None,
    provider: str = "gemini"
) -> str:

    # STEP 1: Format SQL evidence
    sql_context = "No SQL data available."

    if sql_results and sql_results.get("rows"):

        sql_context = f"""
        Generated SQL:
        {sql_results.get("generated_sql")}

        SQL Results:
        {sql_results.get("rows")}
        """

    # STEP 2: Format RAG evidence
    rag_context = "No document information available."

    if rag_results:

        rag_context_parts = []

        for index, chunk in enumerate(rag_results, start=1):

            rag_context_parts.append(f"""
            DOCUMENT CHUNK {index}

            Document Name: {chunk.get('document_name')}
            Document ID: {chunk.get('document_id')}
            Page Number: {chunk.get('page_number')}

            Content:
            {chunk.get('chunk_text')}
            """)

        rag_context = "\n".join(rag_context_parts)

    # STEP 3: Build the combined prompt
    prompt = f"""
    You are Revian, a Revenue Intelligence Assistant.

    Answer the user's question using the evidence provided below.

    SQL DATABASE EVIDENCE:
    {sql_context}

    DOCUMENT EVIDENCE:
    {rag_context}

    RULES:

    1. Use only the provided evidence.
    2. Do not invent facts or make assumptions.
    3. Clearly distinguish structured database information from information found in documents.
    4. Combine SQL and document evidence when both are relevant.
    5. If information is missing, clearly mention it.
    6. If the evidence conflicts, explain the conflict.
    7. Keep the answer clear and concise.

    USER QUESTION:
    {question}

    Provide an accurate answer based on the available evidence.
    """

    # STEP 4: Generate the final answer
    llm = get_llm_provider(provider)

    answer = await llm.generate(prompt)

    return answer