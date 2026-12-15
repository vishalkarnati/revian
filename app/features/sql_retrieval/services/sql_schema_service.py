def get_database_schema() -> str:

    schema = """
    DATABASE SCHEMA:

    1. customers
    - customer_id: BIGINT, PRIMARY KEY
    - customer_name: VARCHAR(255)
    - email: VARCHAR(255)
    - industry: VARCHAR(100)
    - country: VARCHAR(100)
    - created_at: TIMESTAMP


    2. products
    - product_id: BIGINT, PRIMARY KEY
    - product_name: VARCHAR(255)
    - description: TEXT
    - category: VARCHAR(100)
    - base_price: NUMERIC(12,2)
    - billing_frequency: VARCHAR(50)
    - is_active: BOOLEAN
    - created_at: TIMESTAMP


    3. subscriptions
    - subscription_id: BIGINT, PRIMARY KEY
    - customer_id: BIGINT, FOREIGN KEY REFERENCES customers(customer_id)
    - product_id: BIGINT, FOREIGN KEY REFERENCES products(product_id)
    - start_date: DATE
    - end_date: DATE
    - subscription_amount: NUMERIC(12,2)
    - billing_frequency: VARCHAR(50)
    - status: VARCHAR(50)
    - created_at: TIMESTAMP


    4. contracts
    - contract_id: BIGINT, PRIMARY KEY
    - customer_id: BIGINT, FOREIGN KEY REFERENCES customers(customer_id)
    - contract_number: VARCHAR(100)
    - contract_start_date: DATE
    - contract_end_date: DATE
    - contract_value: NUMERIC(14,2)
    - payment_terms: VARCHAR(100)
    - status: VARCHAR(50)
    - document_path: TEXT
    - created_at: TIMESTAMP


    5. invoices
    - invoice_id: BIGINT, PRIMARY KEY
    - customer_id: BIGINT, FOREIGN KEY REFERENCES customers(customer_id)
    - contract_id: BIGINT, FOREIGN KEY REFERENCES contracts(contract_id)
    - invoice_number: VARCHAR(100)
    - invoice_date: DATE
    - due_date: DATE
    - subtotal: NUMERIC(14,2)
    - tax_amount: NUMERIC(14,2)
    - total_amount: NUMERIC(14,2)
    - status: VARCHAR(50)
    - created_at: TIMESTAMP


    6. payments
    - payment_id: BIGINT, PRIMARY KEY
    - invoice_id: BIGINT, FOREIGN KEY REFERENCES invoices(invoice_id)
    - payment_reference: VARCHAR(100)
    - payment_date: DATE
    - amount_paid: NUMERIC(14,2)
    - payment_method: VARCHAR(50)
    - status: VARCHAR(50)
    - created_at: TIMESTAMP


    7. revenue_transactions
    - transaction_id: BIGINT, PRIMARY KEY
    - customer_id: BIGINT, FOREIGN KEY REFERENCES customers(customer_id)
    - subscription_id: BIGINT, FOREIGN KEY REFERENCES subscriptions(subscription_id)
    - invoice_id: BIGINT, FOREIGN KEY REFERENCES invoices(invoice_id)
    - transaction_type: VARCHAR(50)
    - transaction_date: DATE
    - amount: NUMERIC(14,2)
    - currency: VARCHAR(3)
    - description: TEXT
    - created_at: TIMESTAMP


    8. documents
    - document_id: BIGINT, PRIMARY KEY
    - customer_id: BIGINT, FOREIGN KEY REFERENCES customers(customer_id)
    - contract_id: BIGINT, FOREIGN KEY REFERENCES contracts(contract_id)
    - invoice_id: BIGINT, FOREIGN KEY REFERENCES invoices(invoice_id)
    - document_name: VARCHAR(255)
    - document_type: VARCHAR(100)
    - file_path: TEXT
    - mime_type: VARCHAR(100)
    - uploaded_at: TIMESTAMP


    TABLE RELATIONSHIPS:

    - customers.customer_id = subscriptions.customer_id
    - products.product_id = subscriptions.product_id
    - customers.customer_id = contracts.customer_id
    - customers.customer_id = invoices.customer_id
    - contracts.contract_id = invoices.contract_id
    - invoices.invoice_id = payments.invoice_id
    - customers.customer_id = revenue_transactions.customer_id
    - subscriptions.subscription_id = revenue_transactions.subscription_id
    - invoices.invoice_id = revenue_transactions.invoice_id

    DOCUMENT RELATIONSHIPS:

    - customers.customer_id = documents.customer_id
    - contracts.contract_id = documents.contract_id
    - invoices.invoice_id = documents.invoice_id


    IMPORTANT RULES:

    - Only use the tables and columns listed above.
    - Generate PostgreSQL-compatible SQL.
    - Generate SELECT queries only.
    - Never generate INSERT, UPDATE, DELETE, DROP, ALTER or TRUNCATE.
    - Do not generate multiple SQL statements.
    - Use appropriate JOIN conditions when querying multiple tables.

    DOCUMENT-SPECIFIC RULES:

    - Use the documents table to identify uploaded documents.
    - Use documents.customer_id to retrieve documents belonging to a customer.
    - Use documents.contract_id to identify documents associated with a contract.
    - Use documents.invoice_id to identify documents associated with an invoice.
    - Use document_name, document_type and document_id to identify and describe documents.
    - Do not assume that every customer, contract or invoice has an uploaded document.
    - Do not use the documents table to retrieve document contents.
    - Document contents are stored in the RAG system and must be retrieved through RAG.
    - When a question requires document content, retrieve the relevant document_id values
      through SQL so they can be passed to the RAG retrieval service.
    - Never query document_chunks or document_embeddings directly.
    """

    return schema