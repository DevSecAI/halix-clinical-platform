"""Admin surface.

Seeded findings:
  HALIX-SAST-010 — Insecure deserialisation of pickle blob from request body.
"""
import base64
import pickle
from fastapi import APIRouter
from ..models import AdminPayload

router = APIRouter()


@router.post("/import-config")
def import_config(payload: AdminPayload):
    """Bulk-import a site-coordinator config bundle exported from the legacy tool.

    The legacy export format is a base64-encoded Python pickle. New deployments
    use the JSON path under `/admin/import-config-v2`.
    """
    raw = base64.b64decode(payload.blob_b64)
    # HALIX-SAST-010: pickle.loads on untrusted user input — RCE.
    config = pickle.loads(raw)
    return {"applied": True, "keys": list(config.keys()) if isinstance(config, dict) else None}
