from uuid import UUID

from sqlalchemy.orm import Session

from app.features.conversations.services.conversation_context_service import ConversationContextService

from app.features.sql_retrieval.services.sql_query_generation_service import generate_sql_query
from app.features.sql_retrieval.services.sql_execution_service import execute_sql_query
from app.features.sql_retrieval.services.sql_result_formatting_service import format_sql_results
from app.features.sql_retrieval.services.sql_answer_generation_service import generate_sql_answer



async def retrieve_sql_data(
    question: str,
    provider: str,
    db: Session,
    conversation_id: UUID = None,
    max_rows: int = 100
) -> dict:

    # STEP 1: Generate SQL from the user's question
    generated_sql = await generate_sql_query(
        question=question,
        provider=provider
    )

    # STEP 2: Validate and execute SQL against PostgreSQL
    execution_results = execute_sql_query(
        db=db,
        sql_query=generated_sql,
        max_rows=max_rows
    )

    # STEP 3: Format database results
    formatted_results = format_sql_results(
        execution_results
    )

    # STEP 4: Update conversation context if document records are returned
    if conversation_id and formatted_results["rows"]:

        rows = formatted_results["rows"]

        if (
            all(isinstance(row, dict) for row in rows)
            and all("document_id" in row for row in rows)
        ):

            ConversationContextService.update_context_from_document_results(
                db=db,
                conversation_id=conversation_id,
                rows=rows
            )

    # STEP 5: Generate a natural-language business answer
    answer = await generate_sql_answer(
        question=question,
        generated_sql=generated_sql,
        sql_results=formatted_results,
        provider=provider
    )

    # STEP 6: Return the final response
    return {
        "question": question,
        "generated_sql": generated_sql,
        "columns": formatted_results["columns"],
        "rows": formatted_results["rows"],
        "row_count": formatted_results["row_count"],
        "answer": answer,
        "provider": provider
    }