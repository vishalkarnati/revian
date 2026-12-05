from datetime import date, datetime
from decimal import Decimal
from uuid import UUID
from typing import Any


def convert_value(value: Any) -> Any:
    """
    Convert PostgreSQL/Python values into JSON-compatible values.
    """

    if isinstance(value, Decimal):
        return float(value)

    if isinstance(value, (datetime, date)):
        return value.isoformat()

    if isinstance(value, UUID):
        return str(value)

    if isinstance(value, dict):
        return {
            key: convert_value(val)
            for key, val in value.items()
        }

    if isinstance(value, (list, tuple)):
        return [
            convert_value(item)
            for item in value
        ]

    return value


def format_sql_results(results: dict) -> dict:
    """
    Format SQL execution results for API responses.
    """

    columns = results["columns"]
    rows = results["rows"]

    formatted_rows = []

    for row in rows:

        formatted_row = {
            column: convert_value(value)
            for column, value in row.items()
        }

        formatted_rows.append(formatted_row)

    return {
        "columns": columns,
        "rows": formatted_rows,
        "row_count": len(formatted_rows)
    }