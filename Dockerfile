# Base python image
FROM python:3.14.6-slim

# Install uv without fetching a GitHub release asset during build.
RUN python -m pip install --no-cache-dir --root-user-action=ignore uv==0.8.15

# Configure path
ENV PATH="/root/.local/bin/:$PATH"

# Work inside an absolute path
WORKDIR /clashgetter

# Copy project metadata
COPY pyproject.toml uv.lock .python-version ./

# Install python depends
RUN uv sync --locked --no-dev

# Copy application code
COPY src/ ./src

# Run the application from src as the import root.
WORKDIR /clashgetter/src
CMD ["sh", "-c", "uv run --project /clashgetter uvicorn main:app --host 0.0.0.0 --port 8000 --workers ${WORKERS:-1}"]
