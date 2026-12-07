
FROM python:3.10-slim

WORKDIR /app

RUN useradd --create-home --uid 1000 appuser

COPY --chown=appuser:appuser ./public/ ./
COPY --chown=appuser:appuser ./server.py .

USER 1000:1000

EXPOSE 8080

CMD ["python", "server.py"]
