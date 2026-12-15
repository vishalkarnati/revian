from sqlalchemy import text
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from app.features.sql_retrieval.services.sql_validation_service import validate_sql_query


def execute_sql_query( db: Session, sql_query: str, max_rows: int = 100) -> dict:

    # Validate max_rows
    if not 1 <= max_rows <= 1000:
        raise ValueError("max_rows must be between 1 and 1000.")

    # Validate SQL before execution
    validated_sql = validate_sql_query(sql_query)

    try:
        # Execute SQL against PostgreSQL
        result = db.execute(text(validated_sql))

        # Retrieve column names
        columns = list(result.keys())

        # Retrieve a maximum of max_rows records
        rows = result.mappings().fetchmany(max_rows)

        # Convert SQLAlchemy rows into dictionaries
        formatted_rows = [
            dict(row) for row in rows
        ]

        return {
            "columns": columns,
            "rows": formatted_rows,
            "row_count": len(formatted_rows)
        }

    except SQLAlchemyError:
        db.rollback()

        raise RuntimeError(
            "Database query execution failed."
        )