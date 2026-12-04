import tiktoken


class DocumentChunkingService:

    MAX_TOKENS = 500
    OVERLAP_TOKENS = 50

    encoding = tiktoken.get_encoding("cl100k_base")

    @classmethod
    def split_text(cls, text: str, page_number: int | None = None):

        tokens = cls.encoding.encode(text)

        chunks = []

        start = 0

        while start < len(tokens):

            end = min(
                start + cls.MAX_TOKENS,
                len(tokens)
            )

            chunk_tokens = tokens[start:end]

            chunk_text = cls.encoding.decode(chunk_tokens)

            chunks.append({
                "chunk_text": chunk_text,
                "page_number": page_number,
                "token_count": len(chunk_tokens)
            })

            if end == len(tokens):
                break

            start = end - cls.OVERLAP_TOKENS

        return chunks

    @classmethod
    def chunk_document(cls, extracted_content: list[dict]):

        all_chunks = []

        # Handle CSV documents
        if extracted_content and "row_number" in extracted_content[0]:

            combined_text = "\n".join(
                f"Row {section['row_number']}: {section['text']}"
                for section in extracted_content
            )

            all_chunks.extend(
                cls.split_text(combined_text)
            )

        # Handle PDF documents
        else:

            for section in extracted_content:

                page_chunks = cls.split_text(
                    text=section["text"],
                    page_number=section.get("page_number")
                )

                all_chunks.extend(page_chunks)

        # Assign sequential chunk indexes
        for index, chunk in enumerate(all_chunks):

            chunk["chunk_index"] = index

        return all_chunks