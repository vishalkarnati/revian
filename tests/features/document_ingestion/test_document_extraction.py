from pathlib import Path

from app.features.document_ingestion.services.document_extraction_service import (
    DocumentExtractionService
)


# Folder containing uploaded documents
DOCUMENT_FOLDER = Path("storage/documents")


def test_document_extraction():

    files = [
        file for file in DOCUMENT_FOLDER.iterdir()
        if file.suffix.lower() in {".pdf", ".csv"}
    ]

    if not files:
        print("No PDF or CSV files found.")
        return

    for file_path in files:

        print("\n" + "=" * 60)
        print(f"Document: {file_path.name}")
        print("=" * 60)

        try:
            extracted_content = (
                DocumentExtractionService.extract_document(
                    str(file_path)
                )
            )

            print(f"Extracted sections: {len(extracted_content)}")

            for section in extracted_content[:3]:

                print("\nSection:")

                for key, value in section.items():
                    print(f"{key}: {value[:500] if key == 'text' else value}")

        except Exception as error:
            print(f"Extraction failed: {error}")


if __name__ == "__main__":
    test_document_extraction()