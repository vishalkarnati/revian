from app.services.llm_providers_services.factory import get_llm_provider
from app.services.sql_to_query_services.sql_schema_service import get_database_schema


async def generate_sql_query(question: str, provider: str) -> str:

    # Get database schema
    database_schema = get_database_schema()

    # Get the selected LLM provider
    llm = get_llm_provider(provider)

    # Construct the prompt
    prompt = f"""
    You are an expert PostgreSQL SQL query generator.

    Your task is to convert the user's natural language question
    into a PostgreSQL SQL query.

    DATABASE SCHEMA:
    {database_schema}

    USER QUESTION:
    {question}

    INSTRUCTIONS:
    1. Generate PostgreSQL-compatible SQL.
    2. Generate only SELECT queries.
    3. Use only the tables and columns provided in the schema.
    4. Use appropriate JOIN conditions when required.
    5. Do not generate INSERT, UPDATE, DELETE, DROP, ALTER,
       TRUNCATE or other modification statements.
    6. Do not generate multiple SQL statements.
    7. Do not include explanations.
    8. Do not include Markdown code blocks.
    9. Return only the SQL query.

    SQL QUERY:
    """

    # Generate SQL using the selected LLM
    generated_sql = await llm.generate(prompt)

    # Remove unnecessary whitespace
    generated_sql = generated_sql.strip()

    # Remove Markdown code fences if the LLM returns them
    if generated_sql.startswith("```"):

        lines = generated_sql.splitlines()

        if lines[-1].strip() == "```":
            lines = lines[:-1]

        if lines[0].strip().lower() in ("```sql", "```postgresql"):
            lines = lines[1:]

        generated_sql = "\n".join(lines).strip()

    if not generated_sql:
        raise ValueError("The LLM returned an empty SQL query.")

    return generated_sql