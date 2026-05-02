"""Local-file fallback used when S3 is unavailable.

Seeded findings:
  HALIX-SAST-008 — Path traversal in `download(filename)`.
"""
import os
from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

router = APIRouter()
ARCHIVE_ROOT = "/var/halix/archive"


@router.get("/download/{filename}")
def download(filename: str):
    # HALIX-SAST-008: os.path.join with user-controlled `filename`; ../ traversal escapes ARCHIVE_ROOT.
    target = os.path.join(ARCHIVE_ROOT, filename)
    if not os.path.exists(target):
        raise HTTPException(404)
    return FileResponse(target)
