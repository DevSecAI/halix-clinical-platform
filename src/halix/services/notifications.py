"""Outbound notification helper.

Seeded findings:
  HALIX-SAST-009 — SSRF: urlopen on caller-supplied URL.
"""
from urllib.request import urlopen
from fastapi import APIRouter

router = APIRouter()


@router.post("/notify")
def notify(webhook_url: str, body: str):
    """POST `body` to `webhook_url` for downstream monitoring."""
    # HALIX-SAST-009: urlopen on caller-controlled URL allows SSRF
    # (file://, http://169.254.169.254/, internal hosts, etc.).
    response = urlopen(webhook_url, data=body.encode("utf-8"), timeout=5)
    return {"status": response.status}
