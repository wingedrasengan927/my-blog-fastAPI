FROM python:3.13-slim

WORKDIR /app

# Copy dependency files and install dependencies
COPY pyproject.toml uv.lock ./
RUN pip install --no-cache-dir uv && uv pip install --system --no-cache -r pyproject.toml

# Copy application code
COPY . .

# Expose port (Cloud Run passes PORT env var, default to 8080)
ENV PORT=8080

CMD exec uvicorn main:app --host 0.0.0.0 --port $PORT
