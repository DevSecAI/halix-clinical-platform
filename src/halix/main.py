from fastapi import FastAPI
from .routers import enrolments, adverse_events, admin
from .middleware.audit import AuditLoggingMiddleware

app = FastAPI(title="Halix Clinical Platform", version="0.1.0")

app.add_middleware(AuditLoggingMiddleware)

app.include_router(enrolments.router, prefix="/enrolments", tags=["enrolments"])
app.include_router(adverse_events.router, prefix="/aes", tags=["adverse-events"])
app.include_router(admin.router, prefix="/admin", tags=["admin"])


@app.get("/healthz")
def healthz():
    return {"ok": True, "service": "halix"}
