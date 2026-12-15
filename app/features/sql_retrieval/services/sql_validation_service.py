import sqlglot
from sqlglot import exp


# Tables that the LLM is allowed to access
ALLOWED_TABLES = {
    "customers",
    "products",
    "subscriptions",
    "contracts",
    "invoices",
    "payments",
    "revenue_transactions",
    "documents",
}


# Allowed columns across the business and document tables
ALLOWED_COLUMNS = {
    "customer_id",
    "customer_name",
    "email",
    "industry",
    "country",
    "created_at",

    "product_id",
    "product_name",
    "description",
    "category",
    "base_price",
    "billing_frequency",
    "is_active",

    "subscription_id",
    "start_date",
    "end_date",
    "subscription_amount",
    "status",

    "contract_id",
    "contract_number",
    "contract_start_date",
    "contract_end_date",
    "contract_value",
    "payment_terms",
    "document_path",

    "invoice_id",
    "invoice_number",
    "invoice_date",
    "due_date",
    "subtotal",
    "tax_amount",
    "total_amount",

    "payment_id",
    "payment_reference",
    "payment_date",
    "amount_paid",
    "payment_method",

    "transaction_id",
    "transaction_type",
    "transaction_date",
    "amount",
    "currency",

    # Document table columns
    "document_id",
    "document_name",
    "document_type",
    "file_path",
    "mime_type",
    "uploaded_at",
}


# Functions that must never be used
BLOCKED_FUNCTIONS = {
    "pg_sleep",
    "pg_read_file",
    "pg_read_binary_file",
    "pg_ls_dir",
    "pg_terminate_backend",
    "pg_cancel_backend",
    "set_config",
}


def validate_sql_query(sql_query: str) -> str:

    if not sql_query or not sql_query.strip():
        raise ValueError("SQL query cannot be empty.")

    try:
        # Parse the SQL query using PostgreSQL dialect
        parsed_queries = sqlglot.parse(
            sql_query,
            read="postgres"
        )

    except sqlglot.errors.ParseError:
        raise ValueError("Invalid SQL syntax.")

    # Prevent multiple SQL statements
    if len(parsed_queries) != 1:
        raise ValueError("Multiple SQL statements are not allowed.")

    query = parsed_queries[0]

    # Allow SELECT queries only
    if not isinstance(query, exp.Select):
        raise ValueError("Only SELECT queries are allowed.")

    # Prevent SELECT INTO
    if query.args.get("into") is not None:
        raise ValueError("SELECT INTO statements are not allowed.")

    # Validate referenced tables
    referenced_tables = {
        table.name.lower()
        for table in query.find_all(exp.Table)
    }

    if not referenced_tables:
        raise ValueError("Query must reference an allowed table.")

    invalid_tables = referenced_tables - ALLOWED_TABLES

    if invalid_tables:
        raise ValueError(
            f"Unauthorized tables detected: {invalid_tables}"
        )

    # Validate referenced columns
    for column in query.find_all(exp.Column):

        column_name = column.name.lower()

        # Allow table.* and COUNT(*)
        if column_name == "*":
            continue

        if column_name not in ALLOWED_COLUMNS:
            raise ValueError(
                f"Unauthorized column detected: {column_name}"
            )

    # Block dangerous database functions
    for function in query.find_all(exp.Func):

        function_name = function.sql_name().lower()

        if function_name in BLOCKED_FUNCTIONS:
            raise ValueError(
                f"Unauthorized SQL function: {function_name}"
            )

    # Prevent data modification or other dangerous operations
    blocked_expressions = (
        exp.Insert,
        exp.Update,
        exp.Delete,
        exp.Drop,
        exp.Alter,
        exp.Command,
    )

    for expression in blocked_expressions:

        if query.find(expression):
            raise ValueError(
                "Query contains a prohibited SQL operation."
            )

    return query.sql(dialect="postgres")