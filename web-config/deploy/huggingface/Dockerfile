FROM node:22-bookworm-slim AS frontend
WORKDIR /build/frontend
COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci
COPY frontend/ ./
ENV VITE_ADMIN_MODE=false VITE_API_BASE=""
RUN npm run build

FROM python:3.11-slim-bookworm
WORKDIR /app
COPY backend/requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt \
    && useradd --create-home --uid 1000 appuser
COPY --chown=appuser:appuser backend/ ./backend/
COPY --chown=appuser:appuser config/ ./config/
COPY --chown=appuser:appuser data/latoun.sqlite ./data/latoun.sqlite
COPY --from=frontend --chown=appuser:appuser /build/frontend/dist/ ./frontend/dist/
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 \
    LATOUN_READ_ONLY=true \
    LATOUN_FRONTEND_DIST=/app/frontend/dist \
    LATOUN_DATABASE_PATH=/app/data/latoun.sqlite
USER appuser
WORKDIR /app/backend
EXPOSE 7860
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "7860"]
