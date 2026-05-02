# HALIX-IAC-006: container runs as root, no USER directive.
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/
EXPOSE 8000

# Should drop privileges here; intentionally omitted for this demo.
CMD ["uvicorn", "halix.main:app", "--host", "0.0.0.0", "--port", "8000"]
