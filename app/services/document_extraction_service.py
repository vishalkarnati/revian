import csv
import pymupdf

from pathlib import Path


class DocumentExtractionService:

    @staticmethod
    def extract_pdf(file_path: str) -> list[dict]:

        extracted_pages = []

        pdf_document = pymupdf.open(file_path)

        try:
            for page_number, page in enumerate(pdf_document, start=1):

                page_text = page.get_text("text")

                if page_text.strip():

                    extracted_pages.append({
                        "page_number": page_number,
                        "text": page_text.strip()
                    })

        finally:
            pdf_document.close()

        return extracted_pages

    @staticmethod
    def extract_csv(file_path: str) -> list[dict]:

        extracted_rows = []

        with open(
            file_path,
            mode="r",
            encoding="utf-8-sig",
            newline=""
        ) as csv_file:

            csv_reader = csv.DictReader(csv_file)

            for row_number, row in enumerate(csv_reader, start=1):

                row_text = " | ".join(
                    f"{column}: {value}"
                    for column, value in row.items()
                    if value is not None
                )

                if row_text.strip():

                    extracted_rows.append({
                        "row_number": row_number,
                        "text": row_text
                    })

        return extracted_rows

    @classmethod
    def extract_document(cls, file_path: str) -> list[dict]:

        extension = Path(file_path).suffix.lower()

        if extension == ".pdf":
            return cls.extract_pdf(file_path)

        elif extension == ".csv":
            return cls.extract_csv(file_path)

        else:
            raise ValueError(
                f"Unsupported document format: {extension}"
            )