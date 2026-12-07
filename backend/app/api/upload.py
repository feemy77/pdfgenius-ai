from fastapi import APIRouter, UploadFile, File, HTTPException, status
from fastapi.responses import FileResponse

from app.core.config import settings
from app.schemas.document import PDFUploadResponse
from app.services.file_service import save_uploaded_pdf

router = APIRouter(
    prefix="/api/upload",
    tags=["Upload"],
)


@router.post("/pdf", response_model=PDFUploadResponse)
async def upload_pdf(file: UploadFile = File(...)):
    return await save_uploaded_pdf(file)


@router.get("/pdf/{filename}")
def view_uploaded_pdf(filename: str):
    if not filename or "/" in filename or "\\" in filename or ".." in filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid filename.",
        )

    if not filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only PDF files can be viewed.",
        )

    file_path = settings.UPLOAD_DIR / filename

    if not file_path.is_file():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="PDF file not found.",
        )

    return FileResponse(
        path=file_path,
        media_type="application/pdf",
        filename=filename,
    )