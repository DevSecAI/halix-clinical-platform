"""Audit logging middleware.

Seeded findings:
  HALIX-SAST-011 — PII (patient MRN, DOB) emitted to standard logs.
"""
import json
import logging
from starlette.middleware.base import BaseHTTPMiddleware

logger = logging.getLogger("halix.audit")


class AuditLoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        # We snapshot the request body so we have a record of every POST
        # for 21 CFR Part 11 audit purposes. (Real implementation would
        # redact PII before persisting; the benchmark omits redaction.)
        body = b""
        if request.method == "POST":
            body = await request.body()

        response = await call_next(request)

        if body:
            try:
                payload = json.loads(body.decode("utf-8", errors="ignore"))
            except Exception:
                payload = {"_raw": body[:200].decode("utf-8", errors="ignore")}
            # HALIX-SAST-011: logs full payload — patient_mrn, patient_dob, etc.
            logger.info("audit path=%s payload=%s", request.url.path, payload)

        return response
