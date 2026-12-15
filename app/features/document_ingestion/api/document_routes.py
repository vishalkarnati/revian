import uuid
from pathlib import Path

import aiofiles

from fastapi import (APIRouter, UploadFile, File, HTTPException, Depends, Form)

from sqlalchemy.orm import Session

from app.core.database import get_db
from app.features.document_ingestion.models.document import Document

from app.features.document_ingestion.services.document_processing_service import (
    DocumentProcessingService
)


router = APIRouter( prefix="/documents", tags=["Documents"] )


# Allowed file extensions
ALLOWED_EXTENSIONS = {".pdf", ".csv"}

# Maximum file size: 10 MB
MAX_FILE_SIZE = 10 * 1024 * 1024

# Local document storage directory
BASE_DIR = Path(__file__).resolve().parents[4]
DOCUMENT_STORAGE = BASE_DIR / "storage" / "documents"


@router.post("/upload")
async def upload_document(

    file: UploadFile = File(...),

    customer_id: int = Form(...),

    contract_id: int | None = Form(None),

    invoice_id: int | None = Form(None),

    document_type: str | None = Form(None),

    db: Session = Depends(get_db)

):

    # 1. Validate filename
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is required"
        )

    # 2. Validate file extension
    original_filename = Path(file.filename).name

    file_extension = Path(original_filename).suffix.lower()

    if file_extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and CSV files are allowed"
        )

    # 3. Read and validate file size
    file_content = await file.read(MAX_FILE_SIZE + 1)

    file_size = len(file_content)

    if file_size == 0:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty"
        )

    if file_size > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File size exceeds the 10 MB limit"
        )

    # 4. Create storage directory if it doesn't exist
    DOCUMENT_STORAGE.mkdir(
        parents=True,
        exist_ok=True
    )

    # 5. Generate a unique filename
    unique_filename = f"{uuid.uuid4()}{file_extension}"

    file_path = DOCUMENT_STORAGE / unique_filename

    # Store a relative path in PostgreSQL
    relative_file_path = str(
        file_path.relative_to(BASE_DIR)
    )

    try:

        # 6. Save the original file locally
        async with aiofiles.open(file_path, "wb") as uploaded_file:
            await uploaded_file.write(file_content)

        # 7. Create document metadata
        document = Document(

            customer_id=customer_id,

            contract_id=contract_id,

            invoice_id=invoice_id,

            document_name=original_filename,

            document_type=document_type,

            file_path=relative_file_path,

            mime_type=file.content_type

        )

        # 8. Insert metadata into PostgreSQL
        db.add(document)

        db.commit()

        db.refresh(document)

        # Process the uploaded document
        processing_result = DocumentProcessingService.process_document(
            db=db,
            document_id=document.document_id,
            file_path=str(file_path)
        )

        # 9. Return upload details
        return {
            "message": "Document uploaded and processed successfully",
            "document_id": document.document_id,
            "document_name": document.document_name,
            "customer_id": document.customer_id,
            "file_path": document.file_path,
            "file_size": file_size,
            "document_type": document.document_type,
            "uploaded_at": document.uploaded_at,
            "processing": processing_result
        }

    except Exception:

        db.rollback()

        # Remove saved file if database insertion fails
        if file_path.exists():
            file_path.unlink()

        raise HTTPException(
            status_code=500,
            detail="Document upload failed"
        )

    finally:

        await file.close()