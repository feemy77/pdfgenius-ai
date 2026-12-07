from pydantic import BaseModel


class PDFUploadResponse(BaseModel):
    file_id: str
    original_filename: str
    saved_filename: str
    file_size: int
    file_size_mb: float
    content_type: str
    message: str