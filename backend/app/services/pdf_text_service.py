from pathlib import Path

from fastapi import HTTPException, status
from pypdf import PdfReader

from app.core.config import settings

NO_TEXT_MESSAGE = (
    "No extractable text found. "
    "This may be a scanned PDF and may require OCR."
)


def validate_safe_filename(filename: str) -> str:
    if not filename or not filename.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Filename cannot be empty.",
        )

    cleaned = filename.strip()

    if "/" in cleaned or "\\" in cleaned or ".." in cleaned:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid filename. Path characters are not allowed.",
        )

    if not cleaned.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only PDF files are supported.",
        )

    return cleaned


def extract_text_from_pdf(saved_filename: str) -> dict:
    safe_name = validate_safe_filename(saved_filename)
    pdf_path = settings.UPLOAD_DIR / safe_name

    if not pdf_path.is_file():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="PDF file not found in uploads folder.",
        )

    try:
        reader = PdfReader(str(pdf_path))
        total_pages = len(reader.pages)

        page_texts = []
        for index, page in enumerate(reader.pages, start=1):
            page_text = page.extract_text() or ""
            page_texts.append(f"--- Page {index} ---\n{page_text.strip()}\n")

    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Unable to read PDF file. It may be corrupted or encrypted. ({error})",
        )

    full_text = "\n".join(page_texts).strip()
    has_text = any(text.strip() for text in page_texts if "--- Page" not in text)

    if not full_text or len(full_text.replace("--- Page", "").strip()) < 10:
        full_text = NO_TEXT_MESSAGE
        has_text = False

    settings.PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    output_filename = Path(safe_name).stem + ".txt"
    output_path = settings.PROCESSED_DIR / output_filename
    output_path.write_text(full_text, encoding="utf-8")

    return {
        "original_pdf": safe_name,
        "output_filename": output_filename,
        "output_path": f"storage/processed/{output_filename}",
        "total_pages": total_pages,
        "extracted_characters": len(full_text),
        "message": "Text extracted successfully." if has_text else NO_TEXT_MESSAGE,
    }