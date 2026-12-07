from pydantic import BaseModel, Field


class PDFToTextRequest(BaseModel):
    saved_filename: str = Field(
        ...,
        description="The saved_filename returned by the upload API.",
        examples=["a1b2c3d4_sample.pdf"],
    )


class PDFToTextResponse(BaseModel):
    original_pdf: str
    output_filename: str
    output_path: str
    total_pages: int
    extracted_characters: int
    message: str