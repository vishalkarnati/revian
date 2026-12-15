from pathlib import Path

from app.features.document_ingestion.services.document_extraction_service import (
    DocumentExtractionService
)

from app.features.document_ingestion.services.document_chunking_service import (
    DocumentChunkingService
)


DOCUMENT_FOLDER = Path("storage/documents")


def test_document_chunking():

    files = [
        file for file in DOCUMENT_FOLDER.iterdir()
        if file.suffix.lower() in {".pdf", ".csv"}
    ]

    if not files:
        print("No documents found.")
        return

    for file_path in files:

        print("\n" + "=" * 60)
        print(f"Document: {file_path.name}")
        print("=" * 60)

        try:
            # Step 1: Extract complete document content
            extracted_content = (
                DocumentExtractionService.extract_document(
                    str(file_path)
                )
            )

            print(f"Extracted sections: {len(extracted_content)}")

            # Step 2: Split extracted content into chunks
            chunks = DocumentChunkingService.chunk_document(
                extracted_content
            )

            print(f"Total chunks generated: {len(chunks)}")

            # Step 3: Validate chunk sizes
            max_tokens = max(
                (chunk["token_count"] for chunk in chunks),
                default=0
            )

            print(f"Largest chunk: {max_tokens} tokens")

            # Step 4: Display first 3 chunks
            for chunk in chunks[:3]:

                print("\nChunk:")

                print(f"Index: {chunk['chunk_index']}")
                print(f"Page: {chunk['page_number']}")
                print(f"Tokens: {chunk['token_count']}")
                print(f"Text: {chunk['chunk_text'][:500]}")

            # Step 5: Validate all chunks
            assert all(
                chunk["token_count"] <= 500
                for chunk in chunks
            ), "A chunk exceeds the maximum token limit!"

            assert all(
                chunk["chunk_index"] == index
                for index, chunk in enumerate(chunks)
            ), "Chunk indexes are incorrect!"

            print("\nChunk validation successful!")

        except Exception as error:
            print(f"Processing failed: {error}")


if __name__ == "__main__":
    test_document_chunking()