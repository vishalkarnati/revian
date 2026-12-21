# Revian – AI-Powered Business Intelligence Platform

An AI-powered backend platform that brings structured business data and
unstructured documents into one conversational interface. Users can ask
natural-language questions about customers, subscriptions, contracts,
invoices, payments, and uploaded documents. The backend classifies each
question, retrieves the relevant evidence, and uses a Large Language
Model (LLM) to generate an answer.


## 📌 Overview
Revian is a Revenue Intelligence Platform built around a conversational
AI backend. Business information commonly exists in two forms:

1.  **Structured data** -- relational records such as customers,
    products, subscriptions, contracts, invoices, payments, and revenue
    transactions.
2.  **Unstructured data** -- PDF documents such as contracts, policies,
    and other business documents.

Revian combines SQL-based retrieval for structured information with
Retrieval-Augmented Generation (RAG) for document content. A
query-classification service and retrieval orchestrator decide which
retrieval path to execute.

The goal is to let users ask questions in natural language instead of
manually writing SQL queries or searching through multiple PDF files.

## 🎯 Problem Statement
Business users often need information that is distributed across
databases and documents. Answering a question may require several manual
steps:

-   Finding the relevant customer record.
-   Checking invoices, subscriptions, or payment information.
-   Opening one or more documents.
-   Searching for the relevant clauses or details.
-   Combining information from different sources.

A single retrieval method is not suitable for every question. SQL is
effective for structured records and calculations, while semantic
retrieval is more suitable for unstructured document content.

Revian addresses this by routing each question to SQL, RAG, both, or
neither, and then generating a response from the available evidence.

## 🛠️ Technology Stack
| Area | Technology | Purpose |
|---|---|---|
| Programming Language | Python | Backend implementation |
| API Framework | FastAPI | REST API development and endpoint management |
| Database | PostgreSQL | Structured business data and application metadata |
| ORM | SQLAlchemy | Python-to-database mapping and database operations |
| Validation | Pydantic | Request and response schemas and data validation |
| Vector Search | pgvector | Embedding storage and similarity search |
| LLM Providers | Google Gemini, Ollama | Query classification, SQL generation, and answer generation |
| AI Architecture | RAG, Embeddings, Semantic Search | Document-based information retrieval |
| Testing | pytest, pytest-asyncio | Automated and asynchronous integration testing |
| API Documentation | Swagger UI / OpenAPI | API exploration and endpoint testing |

## 🏗️ High-Level Architecture
``` text
                         +----------------------+
                         |        User          |
                         | Natural-language     |
                         | question             |
                         +----------+-----------+
                                    |
                                    v
                         +----------------------+
                         |      FastAPI         |
                         | API / validation     |
                         +----------+-----------+
                                    |
                                    v
                         +----------------------+
                         | Query Classification |
                         | SQL / RAG / HYBRID   |
                         | / NONE + scope       |
                         +----------+-----------+
                                    |
                                    v
                         +----------------------+
                         | Retrieval            |
                         | Orchestrator         |
                         +----+------------+----+
                              |            |
                   SQL path   |            |   RAG path
                              v            v
                    +----------------+  +------------------+
                    | SQL Retrieval  |  | Semantic Search  |
                    | Text-to-SQL    |  | Query embedding  |
                    | Execution      |  | Vector search    |
                    +-------+--------+  +--------+---------+
                            |                    |
                            v                    v
                    +----------------+  +------------------+
                    | PostgreSQL     |  | pgvector         |
                    | Business data  |  | Document chunks  |
                    +-------+--------+  +--------+---------+
                            |                    |
                            +---------+----------+
                                      |
                                      v
                         +----------------------+
                         | Evidence / Answer    |
                         | Generation with LLM  |
                         +----------+-----------+
                                    |
                                    v
                         +----------------------+
                         | Final API response   |
                         +----------------------+
```

The diagram describes the logical flow. SQL and RAG are invoked
conditionally according to the classification; both are not executed for
every request.

## ⚙️ How the Platform Works
At a high level, a question follows this sequence:

1.  A user submits a question through an API.
2.  FastAPI validates the request.
3.  The classification service examines the question and, when
    available, conversation context.
4.  The classification identifies the retrieval type and scope.
5.  The retrieval orchestrator invokes the required service:
    -   SQL retrieval for structured data.
    -   RAG retrieval for document content.
    -   Both services for a hybrid question.
    -   Neither service for a question that does not need retrieval.
6.  Retrieved evidence is passed to answer generation.
7.  The backend returns the answer and relevant retrieval information.

## 🤖 LLM Provider Architecture
The provider architecture follows an abstraction plus factory approach.

### 🔌 Provider Interface

The base provider defines the common contract:

``` python
class LLMProvider(ABC):

    @abstractmethod
    async def generate(self, prompt: str) -> str:
        pass
```

### 🧩 Provider Implementations

Each provider implements the same method but uses its own SDK and API
configuration.

### 🏭 Factory

The factory receives a provider name and returns the matching
implementation. Services call the shared interface instead of directly
depending on Gemini- or Ollama-specific methods.

**Benefits:**

-   Provider-specific code is isolated.
-   Services use a consistent interface.
-   Switching providers does not require rewriting retrieval and
    orchestration logic.
-   Additional providers can be added by implementing the common
    interface and registering them in the factory.

## 📄 Document Ingestion and RAG Pipeline
RAG stands for **Retrieval-Augmented Generation**. It retrieves relevant
external information and supplies it to an LLM as context when
generating an answer.

The document pipeline has two broad stages: ingestion and question
answering.

### 📥 A. Document Ingestion

``` text
PDF document
    |
    v
Text extraction
    |
    v
Text chunking
    |
    v
Embedding generation
    |
    v
Store document metadata, chunks, and embeddings
    |
    v
PostgreSQL + pgvector
```

1.  **Text extraction:** Text is extracted from an uploaded PDF.
2.  **Chunking:** The extracted content is divided into smaller text
    segments. Chunk metadata can include the source document, chunk
    index, and page number.
3.  **Embedding generation:** An embedding model converts each chunk
    into a numerical vector.
4.  **Storage:** Document metadata, text chunks, and embeddings are
    stored in the related PostgreSQL tables. pgvector supports vector
    similarity search.

### 💬 B. Question Answering

``` text
User question
    |
    v
Generate query embedding
    |
    v
Vector similarity search
    |
    v
Retrieve top-k relevant chunks
    |
    v
Build context and prompt
    |
    v
LLM generates answer
    |
    v
Return answer and sources
```

When a user asks a document-related question:

1.  The question is converted into an embedding using the
    query/retrieval embedding configuration.
2.  Vector search compares the query embedding with stored document
    embeddings.
3.  The most similar chunks are retrieved, subject to the search
    parameters and any applied filters.
4.  The RAG service builds a context from the retrieved chunks.
5.  The LLM generates an answer using the question and retrieved
    context.
6.  The response can include source details such as document name, chunk
    ID, page number, and similarity score.

## 🗄️ SQL Retrieval Pipeline
SQL retrieval is used for structured business questions such as customer
lookup, invoice details, subscription information, and revenue-related
records.

``` text
Natural-language question
    |
    v
SQL query generation
    |
    v
SQL execution against PostgreSQL
    |
    v
Format query results
    |
    v
Answer generation
```

Example question:

``` text
Show me the name of customer with ID 12.
```

Illustrative SQL:

``` sql
SELECT customer_name
FROM customers
WHERE customer_id = 12;
```

The SQL retrieval service coordinates query generation, execution,
result formatting, and answer generation. The actual query is generated
dynamically based on the question and the database schema/context
supplied to the SQL-generation component.

**Security note:** LLM-generated SQL must be treated as untrusted input.
Before production use, enforce read-only execution, allowed-table and
column restrictions, query validation, parameterization where
applicable, database-role permissions, timeouts, and row limits. Do not
expose unrestricted database access to generated SQL.

## 🧭 Query Classification
Before retrieval, the application classifies the question to determine
which retrieval approach is appropriate.

### 🗂️ Retrieval Types

| Type | Meaning | Example |
|---|---|---|
| `sql` | Requires structured business data | "Show customer 12's invoices." |
| `rag` | Requires unstructured document content | "Summarize the termination clause in this contract." |
| `hybrid` | Requires structured data and document content | "Show customer 12's revenue and explain the payment terms in their contract." |
| `none` | Does not require database or document retrieval | "Hello, how are you?" |

The classification response also includes:

-   `requires_customer_resolution`
-   `requires_clarification`
-   `reason`

The classification service uses the user's question and available
conversation context to produce a structured Pydantic response.

Classification determines the intended retrieval path. It does not
itself retrieve the business data or document chunks.

## 🚀 Future Improvements
The current implementation establishes the main retrieval architecture.
Before production deployment, the following areas should be strengthened
and evaluated:

1.  **SQL safety:** Validate generated SQL and enforce read-only
    execution, table/column allowlists, restricted database permissions,
    timeouts, and row limits.
2.  **Authorization and tenant isolation:** Enforce access to customers
    and documents using authenticated-user permissions. Conversation
    context must not be treated as authorization.
3.  **Retrieval scope enforcement:** Ensure customer-specific and
    document-specific requests apply backend-controlled metadata
    filters. Avoid unintentionally falling back to unrestricted vector
    search.
4.  **RAG relevance:** Evaluate chunk size and overlap, similarity
    thresholds, metadata filters, and reranking to reduce irrelevant
    retrieved chunks.
5.  **LLM reliability:** Add retries where appropriate, timeouts,
    provider error handling, and fallback behavior.
6.  **Prompt-injection resistance:** Treat retrieved document text as
    untrusted content. Do not allow instructions inside documents to
    override system or application instructions.
7.  **Duplicate generation calls:** Review the SQL retrieval and
    orchestration flow to avoid generating an intermediate answer when
    the orchestrator will generate a final evidence-based answer.
8.  **Observability:** Add structured logs, request IDs, retrieval
    traces, latency measurements, and token/cost tracking.
9.  **Evaluation:** Build a representative evaluation dataset to measure
    classification accuracy, retrieval relevance, answer correctness,
    and source grounding.
10. **API hardening:** Add authentication, authorization, rate limiting,
    request-size limits, and consistent error responses as required by
    deployment needs.
