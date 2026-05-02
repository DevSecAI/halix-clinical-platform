"""Adverse-event ingestion.

Seeded findings:
  HALIX-SAST-007 — OS command injection via subprocess(... shell=True).
"""
import subprocess
from fastapi import APIRouter, HTTPException
from ..models import AdverseEventIn
from ..db import get_conn

router = APIRouter()


@router.post("/")
def report_adverse_event(payload: AdverseEventIn):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO adverse_events (enrolment_id, severity, onset_date, description, attachment) "
        "VALUES (%s, %s, %s, %s, %s)",
        (payload.enrolment_id, payload.severity, payload.onset_date,
         payload.description, payload.attachment_filename),
    )
    conn.commit()

    # Source-document attachments are virus-scanned by an external CLI tool
    # before being copied to the trial archive. The CLI takes a filename arg.
    if payload.attachment_filename:
        # HALIX-SAST-007: shell=True with unsanitised user-controlled filename.
        cmd = f"/opt/halix/bin/scan-attachment {payload.attachment_filename}"
        result = subprocess.run(cmd, shell=True, capture_output=True)
        if result.returncode != 0:
            raise HTTPException(400, f"scan failed: {result.stderr.decode()}")

    return {"ok": True}
