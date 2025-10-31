FROM python:3.11-slim

# system deps
RUN apt-get update && apt-get install -y build-essential libpq-dev gcc \
    tesseract-ocr tesseract-ocr-eng poppler-utils wkhtmltopdf --no-install-recommends \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY backend/pyproject.toml backend/poetry.lock /app/
RUN pip install --upgrade pip
RUN pip install poetry
RUN poetry config virtualenvs.create false \
  && poetry install --no-interaction --no-ansi

COPY backend /app

ENV PYTHONPATH=/app

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]