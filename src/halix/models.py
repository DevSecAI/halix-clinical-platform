from pydantic import BaseModel
from datetime import date
from typing import Optional


class EnrolmentIn(BaseModel):
    trial_id: str
    site_code: str
    patient_mrn: str
    patient_dob: date
    consent_signed: bool


class AdverseEventIn(BaseModel):
    enrolment_id: str
    severity: str
    onset_date: date
    description: str
    attachment_filename: Optional[str] = None


class AdminPayload(BaseModel):
    blob_b64: str  # base64-encoded pickle, see admin.py
