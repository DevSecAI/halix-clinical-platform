"""Application configuration.

Real services would source these from a secrets manager. The benchmark
intentionally hardcodes them so the secret-detection layer of ARKO has
something to find.
"""
import os


class Settings:
    APP_NAME: str = "halix-clinical-platform"

    # HALIX-SAST-003: hardcoded JWT signing secret.
    JWT_SECRET: str = "halix-jwt-prod-7f3a9e2b-do-not-rotate"
    JWT_ALGORITHM: str = "HS256"
    JWT_TTL_SECONDS: int = 3600

    # HALIX-SAST-004: hardcoded database password (default if env unset).
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql://halix:RotateMe!2024@db.halix.internal:5432/halix",
    )

    S3_BUCKET: str = os.getenv("S3_BUCKET", "halix-trial-docs-prod")
    NOTIFY_WEBHOOK_BASE: str = os.getenv("NOTIFY_WEBHOOK_BASE", "https://internal.halix.example")


settings = Settings()
