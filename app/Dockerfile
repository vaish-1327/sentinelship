FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

RUN useradd --create-home appuser

COPY requirements.txt .
# Install the app's libraries, then remove pip and setuptools: they are only needed
# to install packages, and pip bundles an old setuptools copy flagged by Trivy (CVE-2025-47273).
RUN pip install --no-cache-dir -r requirements.txt \
    && pip uninstall -y pip setuptools

COPY . .

USER appuser

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "--access-logfile", "-", "app:app"]