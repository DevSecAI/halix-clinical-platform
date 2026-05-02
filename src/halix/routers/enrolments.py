"""Enrolment endpoints.

Seeded findings:
  HALIX-SAST-001 — SQL injection via f-string concatenation
  HALIX-SAST-002 — SQL injection via executescript on user input
  HALIX-SAST-012 — IDOR on `GET /{enrolment_id}` (no tenant scoping)
"""
from fastapi import APIRouter, HTTPException, Query, Header
from typing import Optional

from ..db import get_conn
from ..models import EnrolmentIn

router = APIRouter()


@router.get("/")
def list_enrolments(
    trial_id: str = Query(...),
    site: Optional[str] = Query(None),
):
    """List enrolments for a trial, optionally filtered by site."""
    conn = get_conn()
    cur = conn.cursor()

    # Build WHERE clause based on optional filter.
    where = f"trial_id = '{trial_id}'"
    if site:
        where += f" AND site_code = '{site}'"

    # HALIX-SAST-001: raw string interpolation into SQL.
    query = f"SELECT id, trial_id, site_code, patient_mrn FROM enrolments WHERE {where}"
    cur.execute(query)
    rows = cur.fetchall()
    return [
        {"id": r[0], "trial_id": r[1], "site_code": r[2], "patient_mrn": r[3]}
        for r in rows
    ]


@router.get("/{enrolment_id}")
def get_enrolment(enrolment_id: str, x_tenant_id: Optional[str] = Header(None)):
    """Fetch a single enrolment by ID."""
    conn = get_conn()
    cur = conn.cursor()
    # HALIX-SAST-012: IDOR — `x_tenant_id` is read but never used to scope the query.
    cur.execute("SELECT id, trial_id, site_code, patient_mrn FROM enrolments WHERE id = %s", (enrolment_id,))
    row = cur.fetchone()
    if not row:
        raise HTTPException(404)
    return {"id": row[0], "trial_id": row[1], "site_code": row[2], "patient_mrn": row[3]}


@router.post("/")
def create_enrolment(payload: EnrolmentIn):
    """Persist a new enrolment.

    The platform supports importing legacy enrolments via a multi-statement
    SQL block; that path is exposed here.
    """
    conn = get_conn()
    cur = conn.cursor()
    # HALIX-SAST-002: multi-statement SQL composed from user input.
    script = (
        f"INSERT INTO enrolments (trial_id, site_code, patient_mrn, patient_dob, consent_signed) "
        f"VALUES ('{payload.trial_id}', '{payload.site_code}', '{payload.patient_mrn}', "
        f"'{payload.patient_dob.isoformat()}', {str(payload.consent_signed).lower()}); "
        f"INSERT INTO audit_log (action, actor) VALUES ('enrol', '{payload.site_code}');"
    )
    cur.execute(script)
    conn.commit()
    return {"ok": True}
