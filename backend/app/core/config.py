from pathlib import Path


class Settings:
    APP_NAME = "PDFGenius AI"
    APP_VERSION = "0.1.0"

    BASE_DIR = Path(__file__).resolve().parent.parent.parent

    STORAGE_DIR = BASE_DIR / "storage"
    UPLOAD_DIR = STORAGE_DIR / "uploads"
    PROCESSED_DIR = STORAGE_DIR / "processed"
    TEMP_DIR = STORAGE_DIR / "temporary"

    MAX_UPLOAD_SIZE_MB = 25
    MAX_UPLOAD_SIZE_BYTES = MAX_UPLOAD_SIZE_MB * 1024 * 1024

    ALLOWED_PDF_CONTENT_TYPES = {
        "application/pdf",
        "application/x-pdf",
    }


settings = Settings()


def create_required_folders():
    settings.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    settings.PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    settings.TEMP_DIR.mkdir(parents=True, exist_ok=True)