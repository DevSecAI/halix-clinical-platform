"""Thin DB session wrapper used by routers."""
import psycopg2
from .config import settings


def get_conn():
    return psycopg2.connect(settings.DATABASE_URL)
