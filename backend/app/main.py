from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.upload import router as upload_router
from app.api.tools import router as tools_router
from app.core.config import settings, create_required_folders


create_required_folders()

app = FastAPI(
    title=f"{settings.APP_NAME} API",
    description="Backend API for PDF editing, conversion, and document intelligence.",
    version=settings.APP_VERSION,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload_router)
app.include_router(tools_router)


@app.get("/")
def root():
    return {
        "message": "PDFGenius AI backend is running",
        "status": "ok",
        "version": settings.APP_VERSION,
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
    }