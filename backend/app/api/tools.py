from fastapi import APIRouter, HTTPException, status
from fastapi.responses import FileResponse

from app.core.config import settings
from app.schemas.tools import PDFToTextRequest, PDFToTextResponse
from app.services.pdf_text_service import extract_text_from_pdf

router = APIRouter(
    prefix="/api/tools",
    tags=["PDF Tools"],
)


@router.post("/pdf-to-text", response_model=PDFToTextResponse)
def pdf_to_text(payload: PDFToTextRequest):
    return extract_text_from_pdf(payload.saved_filename)


@router.get("/download/{filename}")
def download_processed_file(filename: str):
    if not filename or "/" in filename or "\\" in filename or ".." in filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid filename.",
        )

    file_path = settings.PROCESSED_DIR / filename

    if not file_path.is_file():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="File not found.",
        )

    return FileResponse(path=file_path, filename=filename)