FROM python:3.12-slim

WORKDIR /app

# Install Tesseract OCR
RUN apt-get update \
    && apt-get install -y --no-install-recommends tesseract-ocr \
    && rm -rf /var/lib/apt/lists/*

# Install uv
RUN pip install --no-cache-dir uv

# Copy dependency files first for better Docker layer caching
COPY pyproject.toml uv.lock ./

# Install project dependencies
RUN uv sync --locked

# Copy application
COPY . .

# Render provides the PORT environment variable
EXPOSE 10000

# Start FastAPI
CMD ["sh", "-c", "uv run uvicorn backend.main:app --host 0.0.0.0 --port ${PORT:-10000}"]