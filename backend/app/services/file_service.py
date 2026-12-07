import uuid
from pathlib import Path

import aiofiles
from fastapi import UploadFile, HTTPException, status

from app.core.config import settings


def is_pdf_filename(filename: str) -> bool:
    return filename.lower().endswith(".pdf")


def generate_safe_pdf_filename(original_filename: str) -> tuple[str, str]:
    file_id = str(uuid.uuid4())
    safe_name = Path(original_filename).name
    saved_filename = f"{file_id}_{safe_name}"
    return file_id, saved_filename


async def validate_pdf_upload(file: UploadFile) -> bytes:
    if not file.filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No file name provided.",
        )

    if not is_pdf_filename(file.filename):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only PDF files are allowed.",
        )

    if file.content_type not in settings.ALLOWED_PDF_CONTENT_TYPES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid file type. Please upload a valid PDF file.",
        )

    file_bytes = await file.read()

    if len(file_bytes) == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Uploaded file is empty.",
        )

    if len(file_bytes) > settings.MAX_UPLOAD_SIZE_BYTES:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"File too large. Maximum allowed size is {settings.MAX_UPLOAD_SIZE_MB} MB.",
        )

    if not file_bytes.startswith(b"%PDF"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid PDF file. File signature does not match PDF format.",
        )

    return file_bytes


async def save_uploaded_pdf(file: UploadFile) -> dict:
    file_bytes = await validate_pdf_upload(file)

    file_id, saved_filename = generate_safe_pdf_filename(file.filename)
    save_path = settings.UPLOAD_DIR / saved_filename

    async with aiofiles.open(save_path, "wb") as output_file:
        await output_file.write(file_bytes)

    file_size = len(file_bytes)

    return {
        "file_id": file_id,
        "original_filename": file.filename,
        "saved_filename": saved_filename,
        "file_size": file_size,
        "file_size_mb": round(file_size / (1024 * 1024), 2),
        "content_type": file.content_type,
        "message": "PDF uploaded successfully.",
    }