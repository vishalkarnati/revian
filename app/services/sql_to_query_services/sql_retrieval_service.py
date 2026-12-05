from sqlalchemy.orm import Session

from app.services.sql_to_query_services.sql_query_generation_service import generate_sql_query
from app.services.sql_to_query_services.sql_execution_service import execute_sql_query
from app.services.sql_to_query_services.sql_result_formatting_service import format_sql_results
from app.services.sql_to_query_services.sql_answer_generation_service import generate_sql_answer


async def retrieve_sql_data(
    question: str,
    provider: str,
    db: Session,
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


    # STEP 4: Generate a natural-language business answer
    # by passing the same quesion again.
    answer = await generate_sql_answer(
        question=question,
        generated_sql=generated_sql,
        sql_results=formatted_results,
        provider=provider
    )


    # STEP 5: Return the final response
    return {
        "question": question,
        "generated_sql": generated_sql,
        "columns": formatted_results["columns"],
        "rows": formatted_results["rows"],
        "row_count": formatted_results["row_count"],
        "answer": answer,
        "provider": provider
    }