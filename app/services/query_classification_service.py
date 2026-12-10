import json
import re

from sqlalchemy.orm import Session
from uuid import UUID

from app.services.conversation_services.conversation_context_service import ConversationContextService

from app.services.llm_providers_services.factory import get_llm_provider
from app.schemas.query_classification import QueryClassification


async def classify_query(
    question: str,
    provider: str,
    db: Session,
    conversation_id: UUID = None
) -> QueryClassification:


    # Step 1: Load conversation context
    context_information = "No active customer context."

    if conversation_id:
        context = ConversationContextService.get_context(
            db=db,
            conversation_id=conversation_id
        )

        if context:
            context_information = f"""
            Active Customer ID: {context.active_customer_id}
            Active Customer Name: {context.active_customer_name}
            Active Document IDs: {context.active_document_ids}
            """


    # Step 2: Prepare classification prompt
    prompt = f"""
    You are a query classification assistant for a Revenue Intelligence Platform.

    Classify the user's question based on the retrieval method and data scope.

    RETRIEVAL TYPES:

    1. sql:
       Use for structured business data such as revenue, invoices,
       payments, subscriptions, contracts, and customer records.

    2. rag:
       Use for unstructured document content such as contract clauses,
       policies, document summaries, and explanations.

    3. hybrid:
       Use when both structured business data and document content
       are required.

    4. none:
       Use when no database or document retrieval is required.

    RETRIEVAL SCOPES:

    1. current_customer:
       The question refers to the currently active customer.

    2. specific_customer:
       The question explicitly mentions a particular customer.

    3. multiple_customers:
       The question involves comparing or retrieving information
       about multiple customers.

    4. global:
       The question requires organization-wide information.

    5. none:
       No customer or document retrieval scope is required.

    RULES:

    - Use conversation context to understand references such as
      "this customer", "their contract", and "that invoice".
    - Do not invent customer IDs or document IDs.
    - If the customer reference is ambiguous, set
      requires_clarification to true.
    - Set requires_customer_resolution to true when the backend
      needs to identify a customer before retrieval.
    - Return only valid JSON matching the requested structure.

    CONVERSATION CONTEXT:
    {context_information}

    USER QUESTION:
    {question}

    REQUIRED JSON FORMAT:

    {{
        "retrieval_type": "sql | rag | hybrid | none",
        "scope": "current_customer | specific_customer | multiple_customers | global | none",
        "requires_customer_resolution": false,
        "requires_clarification": false,
        "reason": "Brief explanation"
    }}
    """

    # Step 3: Get selected LLM provider
    llm = get_llm_provider(provider)


    # Step 4: Generate classification
    response = await llm.generate(prompt)


    # Step 5: Parse JSON response
    try:
        # Remove Markdown code fences if present
        cleaned_response = re.sub(
            r"^```(?:json)?\s*|\s*```$",
            "",
            response.strip(),
            flags=re.IGNORECASE
        )

        response_data = json.loads(cleaned_response)

        classification = QueryClassification.model_validate(
            response_data
        )

        return classification

    except Exception as e:
        raise ValueError(
            f"Failed to classify query: {str(e)}. "
            f"LLM Response: {response}"
        )